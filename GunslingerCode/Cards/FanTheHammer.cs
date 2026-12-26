using BaseLib.Abstracts;
using Gunslinger.GunslingerCode.Mechanics;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.HoverTips;
using MegaCrit.Sts2.Core.Localization.DynamicVars;
using MegaCrit.Sts2.Core.ValueProps;

namespace Gunslinger.GunslingerCode.Cards;

public sealed class FanTheHammer() : GunslingerCard(2, CardType.Attack, CardRarity.Rare, TargetType.RandomEnemy, ammoCost: int.MinValue)
{
    protected override bool GlowOnLastChamber => true;

    protected override IEnumerable<DynamicVar> CanonicalVars =>
    [
        new DamageVar(7m, ValueProp.Move)
    ];

    protected override IEnumerable<IHoverTip> ExtraHoverTips =>
    [
        GunslingerTips.Ammo,
        GunslingerTips.LastChamber
    ];

    protected override async Task OnPlay(PlayerChoiceContext choiceContext, CardPlay cardPlay)
    {
        int shots = CustomResources<AmmoResource>.Cost(this)?.ResolveXValue() ?? CustomResources<AmmoResource>.AmountSpent(cardPlay);
        bool lastChamber = WasLastChamber;

        if (shots > 0 && CombatState != null)
        {
            var targetsBefore = CombatState.HittableEnemies.ToList();

            await DamageCmd.Attack(DynamicVars.Damage.BaseValue)
                .WithHitCount(shots)
                .FromCard(this, cardPlay)
                .TargetingRandomOpponents(CombatState)
                .WithHitFx("vfx/vfx_heavy_blunt", null, "heavy_attack.mp3")
                .Execute(choiceContext);

            await ChamberManager.ResolveShotOnTargetsAsync(choiceContext, Owner, this, cardPlay, targetsBefore, lastChamber);
        }
    }

    protected override void OnUpgrade()
    {
        EnergyCost.UpgradeBy(-1);
        DynamicVars.Damage.UpgradeValueBy(2m);
    }
}
