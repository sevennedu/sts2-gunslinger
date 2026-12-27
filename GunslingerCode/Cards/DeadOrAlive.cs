using Gunslinger.GunslingerCode.Powers;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.HoverTips;
using MegaCrit.Sts2.Core.Localization.DynamicVars;

namespace Gunslinger.GunslingerCode.Cards;

public sealed class DeadOrAlive() : GunslingerCard(1, CardType.Skill, CardRarity.Uncommon, TargetType.AnyEnemy)
{
    protected override IEnumerable<DynamicVar> CanonicalVars =>
    [
        new PowerVar<BountyMarkPower>(5m),
        new PowerVar<PowderBurnPower>(9m)
    ];

    protected override IEnumerable<IHoverTip> ExtraHoverTips =>
    [
        HoverTipFactory.FromPower<BountyMarkPower>(),
        HoverTipFactory.FromPower<PowderBurnPower>()
    ];

    protected override async Task OnPlay(PlayerChoiceContext choiceContext, CardPlay cardPlay)
    {
        ArgumentNullException.ThrowIfNull(cardPlay.Target);

        await PowerCmd.Apply<BountyMarkPower>(choiceContext, cardPlay.Target, DynamicVars["BountyMarkPower"].BaseValue, Owner.Creature, this);
        await PowerCmd.Apply<PowderBurnPower>(choiceContext, cardPlay.Target, DynamicVars["PowderBurnPower"].BaseValue, Owner.Creature, this);
    }

    protected override void OnUpgrade()
    {
        DynamicVars["BountyMarkPower"].UpgradeValueBy(2m);
        DynamicVars["PowderBurnPower"].UpgradeValueBy(2m);
    }
}
