using BaseLib.Abstracts;
using BaseLib.Extensions;
using BaseLib.Utils;
using Gunslinger.GunslingerCode.Character;
using Gunslinger.GunslingerCode.Extensions;
using Gunslinger.GunslingerCode.Mechanics;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Commands.Builders;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;

namespace Gunslinger.GunslingerCode.Cards;

/// <summary>
/// Base class for all Gunslinger cards, supporting custom Ammo costs, Last Chamber / Empty Cylinder gold glow cues, and custom portrait loading.
/// </summary>
[Pool(typeof(GunslingerCardPool))]
public abstract class GunslingerCard : CustomCardModel
{
    protected GunslingerCard(
        int cost,
        CardType type,
        CardRarity rarity,
        TargetType target,
        int ammoCost = -1,
        bool showInCardLibrary = true)
        : base(cost, type, rarity, target, showInCardLibrary)
    {
        if (ammoCost == int.MinValue)
        {
            CustomResources<AmmoResource>.SetXCost(this);
        }
        else if (ammoCost >= 0)
        {
            CustomResources<AmmoResource>.SetCanonicalCost(this, ammoCost);
        }
    }

    /// <summary>
    /// Override to true on cards that have a [Last Chamber / Última Bala] bonus so they glow gold when playing them will empty the cylinder!
    /// </summary>
    protected virtual bool GlowOnLastChamber => false;

    /// <summary>
    /// Override to true on cards that have an [Empty Cylinder / Tambor Vazio] bonus so they glow gold at 0 Ammo!
    /// </summary>
    protected virtual bool GlowOnEmptyCylinder => false;

    // The mark stays on the card from its last play; a free play or a Replay spends no round, so it must not count again.
    public override Task BeforeCardPlayed(CardPlay cardPlay)
    {
        if (cardPlay.Card == this && (cardPlay.IsAutoPlay || cardPlay.PlayIndex > 0 || !ChamberManager.CostsAmmo(this)))
        {
            ChamberManager.SetCardFiredLastChamber(this, false);
            ChamberManager.SetAmmoSpentOn(this, 0);
        }
        return Task.CompletedTask;
    }

    protected bool WasLastChamber => ChamberManager.DidCardFireLastChamber(this);

    protected bool IsCylinderEmpty => Owner != null && ChamberManager.IsEmpty(Owner);

    protected override bool ShouldGlowGoldInternal =>
        (GlowOnLastChamber && ChamberManager.WillCardEmptyCylinder(this)) ||
        (GlowOnEmptyCylinder && IsCylinderEmpty);

    /// <summary>Fires this card's Damage at its target (or at ALL enemies) and settles special rounds and the Last Chamber.</summary>
    protected async Task<AttackCommand> ShootAsync(PlayerChoiceContext choiceContext, CardPlay cardPlay, int hits = 1)
    {
        bool lastChamber = WasLastChamber;
        var targets = TargetType == TargetType.AnyEnemy ? [cardPlay.Target!] : CombatState!.HittableEnemies.ToList();
        var attack = DamageCmd.Attack(DynamicVars.Damage.BaseValue).WithHitCount(hits).FromCard(this, cardPlay);
        attack = TargetType == TargetType.AnyEnemy ? attack.Targeting(cardPlay.Target!) : attack.TargetingAllOpponents(CombatState!);
        await attack.WithHitFx("vfx/vfx_heavy_blunt", null, "heavy_attack.mp3").Execute(choiceContext);
        await ChamberManager.ResolveShotOnTargetsAsync(choiceContext, Owner, this, cardPlay, targets, lastChamber);
        return attack;
    }

    protected override string PortraitPngPath => $"{Id.Entry.RemovePrefix().ToLowerInvariant()}.png".BigCardImagePath();
    public override string PortraitPath => $"{Id.Entry.RemovePrefix().ToLowerInvariant()}.png".CardImagePath();
    public override string BetaPortraitPath => $"beta/{Id.Entry.RemovePrefix().ToLowerInvariant()}.png".CardImagePath();
}
