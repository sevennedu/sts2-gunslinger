using System.Runtime.CompilerServices;
using BaseLib.Abstracts;
using Gunslinger.GunslingerCode.Powers;
using Gunslinger.GunslingerCode.Relics;
using MegaCrit.Sts2.Core.Combat;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.Entities.Creatures;
using MegaCrit.Sts2.Core.Entities.Players;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.Models;
using MegaCrit.Sts2.Core.Models.Powers;
using MegaCrit.Sts2.Core.ValueProps;

namespace Gunslinger.GunslingerCode.Mechanics;

/// <summary>
/// Central coordinator for the Gunslinger's cylinder (Ammo), Quick Reloads, Last Chamber triggers, and Specialty Rounds.
/// </summary>
public static class ChamberManager
{
    private sealed class CardShotState
    {
        public bool FiredLastChamber;
        public int AmmoSpent;
    }

    private static readonly ConditionalWeakTable<AbstractModel, CardShotState> ShotStates = new();

    public static void SetCardFiredLastChamber(AbstractModel? model, bool fired)
    {
        if (model == null) return;
        ShotStates.GetOrCreateValue(model).FiredLastChamber = fired;
    }

    public static bool DidCardFireLastChamber(AbstractModel? model)
    {
        return model != null && ShotStates.TryGetValue(model, out var state) && state.FiredLastChamber;
    }

    public static void SetAmmoSpentOn(AbstractModel? model, int amount)
    {
        if (model != null) ShotStates.GetOrCreateValue(model).AmmoSpent = amount;
    }

    public static int AmmoSpentOn(AbstractModel model) => ShotStates.TryGetValue(model, out var state) ? state.AmmoSpent : 0;

    public static AmmoResource? GetResource(Player? player)
    {
        if (player?.PlayerCombatState == null) return null;
        return CustomResources<AmmoResource>.TryGet(player.PlayerCombatState, out var res) ? res : null;
    }

    public static int GetAmmo(Player? player)
    {
        return GetResource(player)?.Amount ?? 0;
    }

    public static int GetMaxAmmo(Player? player)
    {
        int cap = AmmoResource.DefaultCylinderCapacity;
        if (player == null) return cap;

        var res = GetResource(player);
        if (res != null)
        {
            cap += res.ExtraCapacity;
        }

        if (player.Creature != null)
        {
            cap += player.Creature.GetPowerAmount<BandolierPower>();
        }

        if (player.Relics.OfType<ObsidianCylinder>().Any())
        {
            cap += ObsidianCylinder.BonusCapacity;
        }

        return Math.Max(1, cap);
    }

    public static bool IsEmpty(Player? player) => GetAmmo(player) == 0;

    public static bool ReloadedThisTurn(Player? player) => GetResource(player)?.ReloadedThisTurn ?? false;

    public static bool WillCardEmptyCylinder(CardModel card)
    {
        var owner = card.Owner;
        if (owner == null) return false;
        int current = GetAmmo(owner);
        if (current <= 0) return false;

        var cost = CustomResources<AmmoResource>.Cost(card);
        if (cost == null) return false;
        if (cost.CostsX) return true;

        int toSpend = cost.GetAmountToSpend();
        return toSpend > 0 && current == toSpend;
    }

    public static bool CostsAmmo(CardModel? card)
    {
        if (card == null) return false;
        int canonical = CustomResources<AmmoResource>.CanonicalCost(card);
        return canonical > 0 || canonical == int.MinValue;
    }

    /// <summary>
    /// Reloads the cylinder up to its current maximum capacity and triggers Iron Grit / reload animations.
    /// Returns the actual number of bullets loaded.
    /// </summary>
    public static async Task<int> ReloadAsync(
        PlayerChoiceContext? choiceContext,
        Player player,
        int amount,
        CardPlay? cardPlay = null,
        bool fullReload = false,
        bool triggerHooks = true)
    {
        var res = GetResource(player);
        if (res == null) return 0;

        int max = GetMaxAmmo(player);
        int before = res.Amount;
        int target = fullReload ? max : Math.Clamp(before + amount, 0, max);
        int gained = Math.Max(0, target - before);

        res.Amount = target;

        if (triggerHooks && (gained > 0 || fullReload))
        {
            res.ReloadedThisTurn = true;
            res.ReloadCountThisTurn++;

            if (player.Creature != null && player.Creature.IsAlive)
            {
                await CreatureCmd.TriggerAnim(player.Creature, "Cast", 0.12f);

                int grit = player.Creature.GetPowerAmount<IronGritPower>();
                if (grit > 0)
                {
                    player.Creature.GetPower<IronGritPower>()?.TriggerFlash();
                    await CreatureCmd.GainBlock(player.Creature, grit, ValueProp.Unpowered, cardPlay);
                }
            }
        }

        return gained;
    }

    /// <summary>
    /// Empties all remaining bullets in the cylinder and returns how many were spent.
    /// </summary>
    public static async Task<int> EmptyCylinderAsync(ICombatState combatState, Player player, CardModel spender)
    {
        var res = GetResource(player);
        if (res == null || res.Amount <= 0) return 0;

        int toSpend = res.Amount;
        await res.Spend<AmmoResource>(combatState, spender, toSpend, optional: false);
        return toSpend;
    }

    /// <summary>
    /// Consumes 1 stack of active Specialty Rounds (Piercing / Incendiary / Venom / Cryo / Storm) after a bullet attack and
    /// triggers Powder Burn detonation if this shot fired the Last Chamber!
    /// </summary>
    public static async Task ResolveShotOnTargetsAsync(
        PlayerChoiceContext choiceContext,
        Player owner,
        CardModel cardSource,
        CardPlay? cardPlay,
        IEnumerable<Creature> rawTargets,
        bool wasLastChamber)
    {
        var targets = rawTargets.Where(t => t != null && t.IsAlive).Distinct().ToList();
        var shooter = owner.Creature;
        if (shooter == null || !shooter.IsAlive) return;

        if (shooter.CombatState != null && shooter.GetPower<HailOfBulletsPower>()?.IsSpreading(cardSource) == true)
            targets = shooter.CombatState.HittableEnemies.ToList();

        // 1. Armor-Piercing Round: applies 1 Vulnerable to hit targets & consumes 1 stack
        var piercing = shooter.GetPower<PiercingAmmoPower>();
        if (piercing != null && piercing.Amount > 0)
        {
            piercing.TriggerFlash();
            foreach (var target in targets)
            {
                if (target.IsAlive)
                {
                    await PowerCmd.Apply<VulnerablePower>(choiceContext, target, 1m, shooter, cardSource);
                }
            }
            await PowerCmd.ModifyAmount(choiceContext, piercing, -1m, shooter, cardSource);
        }

        // 2. Incendiary Round: applies Powder Burn to hit targets & consumes 1 stack
        var incendiary = shooter.GetPower<IncendiaryAmmoPower>();
        if (incendiary != null && incendiary.Amount > 0)
        {
            incendiary.TriggerFlash();
            foreach (var target in targets)
            {
                if (target.IsAlive)
                {
                    await PowerCmd.Apply<PowderBurnPower>(choiceContext, target, IncendiaryAmmoPower.PowderBurnPerShot, shooter, cardSource);
                }
            }
            await PowerCmd.ModifyAmount(choiceContext, incendiary, -1m, shooter, cardSource);
        }

        // 3. Venom and Cryo Rounds: apply Poison / Weak to hit targets & consume 1 stack
        if (shooter.GetPower<VenomAmmoPower>() is { Amount: > 0 } venom)
        {
            venom.TriggerFlash();
            await PowerCmd.Apply<PoisonPower>(choiceContext, targets.Where(t => t.IsAlive).ToList(), VenomAmmoPower.PoisonPerShot, shooter, cardSource);
            await PowerCmd.ModifyAmount(choiceContext, venom, -1m, shooter, cardSource);
        }
        if (shooter.GetPower<CryoAmmoPower>() is { Amount: > 0 } cryo)
        {
            cryo.TriggerFlash();
            await PowerCmd.Apply<WeakPower>(choiceContext, targets.Where(t => t.IsAlive).ToList(), CryoAmmoPower.WeakPerShot, shooter, cardSource);
            await PowerCmd.ModifyAmount(choiceContext, cryo, -1m, shooter, cardSource);
        }

        // 4. Storm Round: lightning jumps to ALL enemies, not only the hit ones, sets off their Powder Burn & consumes 1 stack
        if (shooter.GetPower<StormAmmoPower>() is { Amount: > 0 } storm && shooter.CombatState != null)
        {
            storm.TriggerFlash();
            await PowerCmd.ModifyAmount(choiceContext, storm, -1m, shooter, cardSource);
            await CreatureCmd.Damage(choiceContext, shooter.CombatState.HittableEnemies.ToList(), StormAmmoPower.DamagePerShot, ValueProp.Unpowered, shooter);
            await DetonateAsync(choiceContext, shooter.CombatState.HittableEnemies, shooter, cardSource, cardPlay);
        }

        // 5. Last Chamber Detonation: if this shot emptied the cylinder, detonate any Powder Burn on hit targets for 2x damage!
        if (wasLastChamber)
        {
            await DetonateAsync(choiceContext, targets, shooter, cardSource, cardPlay);
        }
    }

    public static async Task LoadEachSpecialRoundAsync(PlayerChoiceContext choiceContext, Player player, decimal rounds, CardModel cardSource)
    {
        await PowerCmd.Apply<PiercingAmmoPower>(choiceContext, player.Creature, rounds, player.Creature, cardSource);
        await PowerCmd.Apply<IncendiaryAmmoPower>(choiceContext, player.Creature, rounds, player.Creature, cardSource);
        await PowerCmd.Apply<VenomAmmoPower>(choiceContext, player.Creature, rounds, player.Creature, cardSource);
        await PowerCmd.Apply<CryoAmmoPower>(choiceContext, player.Creature, rounds, player.Creature, cardSource);
        await PowerCmd.Apply<StormAmmoPower>(choiceContext, player.Creature, rounds, player.Creature, cardSource);
    }

    /// <summary>Explodes the Powder Burn of every living target for double damage.</summary>
    public static async Task DetonateAsync(PlayerChoiceContext choiceContext, IEnumerable<Creature> targets, Creature shooter, CardModel cardSource, CardPlay? cardPlay)
    {
        foreach (var target in targets.ToList())
        {
            if (target.IsAlive && target.GetPower<PowderBurnPower>() is { Amount: > 0 } burn)
                await burn.DetonateAsync(choiceContext, shooter, cardSource, cardPlay);
        }
    }
}
