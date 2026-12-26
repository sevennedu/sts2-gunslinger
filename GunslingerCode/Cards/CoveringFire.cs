using Gunslinger.GunslingerCode.Mechanics;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.HoverTips;
using MegaCrit.Sts2.Core.Localization.DynamicVars;
using MegaCrit.Sts2.Core.ValueProps;

namespace Gunslinger.GunslingerCode.Cards;

public sealed class CoveringFire() : GunslingerCard(2, CardType.Attack, CardRarity.Uncommon, TargetType.AllEnemies, ammoCost: 2)
{
    protected override IEnumerable<DynamicVar> CanonicalVars =>
    [
        new DamageVar(8m, ValueProp.Move),
        new BlockVar(10m, ValueProp.Move)
    ];

    protected override IEnumerable<IHoverTip> ExtraHoverTips =>
    [
        GunslingerTips.Ammo
    ];

    protected override async Task OnPlay(PlayerChoiceContext choiceContext, CardPlay cardPlay)
    {
        bool lastChamber = WasLastChamber;
        var targets = CombatState?.HittableEnemies.ToList() ?? [];

        await DamageCmd.Attack(DynamicVars.Damage.BaseValue)
            .FromCard(this, cardPlay)
            .TargetingAllOpponents(CombatState!)
            .WithHitFx("vfx/vfx_dagger_spray", null, "heavy_attack.mp3")
            .Execute(choiceContext);

        await ChamberManager.ResolveShotOnTargetsAsync(choiceContext, Owner, this, cardPlay, targets, lastChamber);
        await CreatureCmd.GainBlock(Owner.Creature, DynamicVars.Block, cardPlay);
    }

    protected override void OnUpgrade()
    {
        DynamicVars.Damage.UpgradeValueBy(2m);
        DynamicVars.Block.UpgradeValueBy(2m);
    }
}
