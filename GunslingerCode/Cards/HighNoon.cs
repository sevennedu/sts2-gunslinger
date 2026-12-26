using Gunslinger.GunslingerCode.Mechanics;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.HoverTips;
using MegaCrit.Sts2.Core.Localization.DynamicVars;
using MegaCrit.Sts2.Core.Models.Powers;
using MegaCrit.Sts2.Core.ValueProps;

namespace Gunslinger.GunslingerCode.Cards;

public sealed class HighNoon() : GunslingerCard(2, CardType.Attack, CardRarity.Rare, TargetType.AllEnemies, ammoCost: 1)
{
    protected override bool GlowOnLastChamber => true;

    protected override IEnumerable<DynamicVar> CanonicalVars =>
    [
        new DamageVar(16m, ValueProp.Move),
        new DynamicVar("BonusDamage", 14m),
        new PowerVar<VulnerablePower>(2m)
    ];

    protected override IEnumerable<IHoverTip> ExtraHoverTips =>
    [
        GunslingerTips.Ammo,
        GunslingerTips.LastChamber,
        HoverTipFactory.FromPower<VulnerablePower>()
    ];

    protected override async Task OnPlay(PlayerChoiceContext choiceContext, CardPlay cardPlay)
    {
        bool lastChamber = WasLastChamber;
        decimal baseDmg = DynamicVars.Damage.BaseValue + (lastChamber ? DynamicVars["BonusDamage"].BaseValue : 0m);
        var targets = CombatState?.HittableEnemies.ToList() ?? [];

        await DamageCmd.Attack(baseDmg)
            .FromCard(this, cardPlay)
            .TargetingAllOpponents(CombatState!)
            .WithHitFx(lastChamber ? "vfx/vfx_grand_finale_impact" : "vfx/vfx_giant_horizontal_slash", null, "heavy_attack.mp3")
            .Execute(choiceContext);

        await ChamberManager.ResolveShotOnTargetsAsync(choiceContext, Owner, this, cardPlay, targets, lastChamber);

        if (lastChamber && CombatState != null)
        {
            await PowerCmd.Apply<VulnerablePower>(choiceContext, CombatState.HittableEnemies, DynamicVars.Vulnerable.BaseValue, Owner.Creature, this);
        }
    }

    protected override void OnUpgrade()
    {
        DynamicVars.Damage.UpgradeValueBy(6m);
        DynamicVars["BonusDamage"].UpgradeValueBy(4m);
    }
}
