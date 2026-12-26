using Gunslinger.GunslingerCode.Mechanics;
using Gunslinger.GunslingerCode.Powers;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.HoverTips;
using MegaCrit.Sts2.Core.Localization.DynamicVars;

namespace Gunslinger.GunslingerCode.Cards;

public sealed class RussianRoulette() : GunslingerCard(0, CardType.Skill, CardRarity.Rare, TargetType.Self)
{
    protected override bool GlowOnEmptyCylinder => true;

    public override IEnumerable<CardKeyword> CanonicalKeywords => [CardKeyword.Exhaust];

    protected override IEnumerable<DynamicVar> CanonicalVars =>
    [
        new CardsVar(3),
        new PowerVar<PiercingAmmoPower>(3m)
    ];

    protected override IEnumerable<IHoverTip> ExtraHoverTips =>
    [
        GunslingerTips.Ammo,
        GunslingerTips.EmptyCylinder,
        GunslingerTips.LastChamber,
        HoverTipFactory.FromPower<PiercingAmmoPower>()
    ];

    protected override async Task OnPlay(PlayerChoiceContext choiceContext, CardPlay cardPlay)
    {
        if (IsCylinderEmpty)
        {
            await ChamberManager.ReloadAsync(choiceContext, Owner, 0, cardPlay, fullReload: true);
            await PlayerCmd.GainEnergy(1m, Owner);
            await PowerCmd.Apply<PiercingAmmoPower>(choiceContext, Owner.Creature, DynamicVars["PiercingAmmoPower"].BaseValue, Owner.Creature, this);
        }
        else if (CombatState != null)
        {
            await ChamberManager.EmptyCylinderAsync(CombatState, Owner, this);
            await PlayerCmd.GainEnergy(2m, Owner);
            await CardPileCmd.Draw(choiceContext, DynamicVars.Cards.BaseValue, Owner);
        }
    }

    protected override void OnUpgrade()
    {
        DynamicVars.Cards.UpgradeValueBy(1m);
        DynamicVars["PiercingAmmoPower"].UpgradeValueBy(1m);
    }
}
