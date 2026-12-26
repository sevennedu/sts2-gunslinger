using Gunslinger.GunslingerCode.Mechanics;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.HoverTips;
using MegaCrit.Sts2.Core.Localization.DynamicVars;
using MegaCrit.Sts2.Core.ValueProps;

namespace Gunslinger.GunslingerCode.Cards;

public sealed class SweepingFire() : GunslingerCard(1, CardType.Attack, CardRarity.Common, TargetType.AllEnemies, ammoCost: 3)
{
    protected override IEnumerable<DynamicVar> CanonicalVars =>
    [
        new DamageVar(5m, ValueProp.Move),
        new HitCountVar(3)
    ];

    protected override IEnumerable<IHoverTip> ExtraHoverTips =>
    [
        GunslingerTips.Ammo
    ];

    protected override async Task OnPlay(PlayerChoiceContext choiceContext, CardPlay cardPlay)
    {
        await ShootAsync(choiceContext, cardPlay, DynamicVars.HitCount.IntValue);
    }

    protected override void OnUpgrade()
    {
        DynamicVars.Damage.UpgradeValueBy(1m);
    }
}
