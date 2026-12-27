using Gunslinger.GunslingerCode.Mechanics;
using Gunslinger.GunslingerCode.Powers;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.HoverTips;
using MegaCrit.Sts2.Core.Localization.DynamicVars;
using MegaCrit.Sts2.Core.ValueProps;

namespace Gunslinger.GunslingerCode.Cards;

public sealed class ExplosiveShell() : GunslingerCard(2, CardType.Attack, CardRarity.Uncommon, TargetType.AllEnemies, ammoCost: 3)
{
    protected override IEnumerable<DynamicVar> CanonicalVars =>
    [
        new DamageVar(12m, ValueProp.Move),
        new PowerVar<PowderBurnPower>(4m)
    ];

    protected override IEnumerable<IHoverTip> ExtraHoverTips =>
    [
        GunslingerTips.Ammo,
        HoverTipFactory.FromPower<PowderBurnPower>()
    ];

    protected override async Task OnPlay(PlayerChoiceContext choiceContext, CardPlay cardPlay)
    {
        bool lastChamber = WasLastChamber;
        var targets = CombatState?.HittableEnemies.ToList() ?? [];

        await DamageCmd.Attack(DynamicVars.Damage.BaseValue)
            .FromCard(this, cardPlay)
            .TargetingAllOpponents(CombatState!)
            .WithHitFx("vfx/vfx_heavy_blunt", null, "heavy_attack.mp3")
            .Execute(choiceContext);

        if (CombatState != null)
        {
            await ChamberManager.DetonateAsync(choiceContext, CombatState.HittableEnemies, Owner.Creature, this, cardPlay);
            await PowerCmd.Apply<PowderBurnPower>(choiceContext, CombatState.HittableEnemies, DynamicVars["PowderBurnPower"].BaseValue, Owner.Creature, this);
        }

        await ChamberManager.ResolveShotOnTargetsAsync(choiceContext, Owner, this, cardPlay, targets, lastChamber);
    }

    protected override void OnUpgrade()
    {
        DynamicVars.Damage.UpgradeValueBy(3m);
        DynamicVars["PowderBurnPower"].UpgradeValueBy(2m);
    }
}
