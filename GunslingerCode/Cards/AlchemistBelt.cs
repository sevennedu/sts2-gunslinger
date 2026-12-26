using Gunslinger.GunslingerCode.Mechanics;
using Gunslinger.GunslingerCode.Powers;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.HoverTips;
using MegaCrit.Sts2.Core.Localization.DynamicVars;

namespace Gunslinger.GunslingerCode.Cards;

public sealed class AlchemistBelt() : GunslingerCard(1, CardType.Skill, CardRarity.Rare, TargetType.Self)
{
    public override IEnumerable<CardKeyword> CanonicalKeywords => [CardKeyword.Exhaust];

    protected override IEnumerable<DynamicVar> CanonicalVars =>
    [
        new DynamicVar("AmmoGain", 2m),
        new DynamicVar("Rounds", 1m)
    ];

    protected override IEnumerable<IHoverTip> ExtraHoverTips =>
    [
        GunslingerTips.Ammo,
        HoverTipFactory.FromPower<PiercingAmmoPower>(),
        HoverTipFactory.FromPower<IncendiaryAmmoPower>(),
        HoverTipFactory.FromPower<VenomAmmoPower>(),
        HoverTipFactory.FromPower<CryoAmmoPower>(),
        HoverTipFactory.FromPower<StormAmmoPower>()
    ];

    protected override async Task OnPlay(PlayerChoiceContext choiceContext, CardPlay cardPlay)
    {
        await ChamberManager.ReloadAsync(choiceContext, Owner, DynamicVars["AmmoGain"].IntValue, cardPlay);
        decimal rounds = DynamicVars["Rounds"].BaseValue;
        await PowerCmd.Apply<PiercingAmmoPower>(choiceContext, Owner.Creature, rounds, Owner.Creature, this);
        await PowerCmd.Apply<IncendiaryAmmoPower>(choiceContext, Owner.Creature, rounds, Owner.Creature, this);
        await PowerCmd.Apply<VenomAmmoPower>(choiceContext, Owner.Creature, rounds, Owner.Creature, this);
        await PowerCmd.Apply<CryoAmmoPower>(choiceContext, Owner.Creature, rounds, Owner.Creature, this);
        await PowerCmd.Apply<StormAmmoPower>(choiceContext, Owner.Creature, rounds, Owner.Creature, this);
    }

    protected override void OnUpgrade()
    {
        DynamicVars["Rounds"].UpgradeValueBy(1m);
    }
}
