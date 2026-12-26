using Gunslinger.GunslingerCode.Mechanics;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.HoverTips;
using MegaCrit.Sts2.Core.Localization.DynamicVars;

namespace Gunslinger.GunslingerCode.Cards;

public sealed class QuickReload() : GunslingerCard(1, CardType.Skill, CardRarity.Basic, TargetType.Self)
{
    protected override bool GlowOnEmptyCylinder => true;

    public override IEnumerable<CardKeyword> CanonicalKeywords => [CardKeyword.Retain];

    protected override IEnumerable<DynamicVar> CanonicalVars =>
    [
        new DynamicVar("AmmoGain", 4m),
        new CardsVar(1)
    ];

    protected override IEnumerable<IHoverTip> ExtraHoverTips =>
    [
        GunslingerTips.Ammo,
        GunslingerTips.EmptyCylinder
    ];

    protected override async Task OnPlay(PlayerChoiceContext choiceContext, CardPlay cardPlay)
    {
        bool wasEmpty = IsCylinderEmpty;
        int reloadAmount = DynamicVars["AmmoGain"].IntValue + (wasEmpty ? 2 : 0);

        await ChamberManager.ReloadAsync(choiceContext, Owner, reloadAmount, cardPlay);

        if (wasEmpty)
        {
            await CardPileCmd.Draw(choiceContext, DynamicVars.Cards.BaseValue, Owner);
        }
    }

    protected override void OnUpgrade()
    {
        EnergyCost.UpgradeBy(-1);
    }
}
