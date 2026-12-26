using Gunslinger.GunslingerCode.Mechanics;
using Gunslinger.GunslingerCode.Powers;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.HoverTips;
using MegaCrit.Sts2.Core.Localization.DynamicVars;
using MegaCrit.Sts2.Core.Models.Powers;

namespace Gunslinger.GunslingerCode.Cards;

public sealed class VenomRounds() : GunslingerCard(1, CardType.Skill, CardRarity.Uncommon, TargetType.Self)
{
    protected override IEnumerable<DynamicVar> CanonicalVars =>
    [
        new DynamicVar("AmmoGain", 2m),
        new PowerVar<VenomAmmoPower>(2m)
    ];

    protected override IEnumerable<IHoverTip> ExtraHoverTips =>
    [
        GunslingerTips.Ammo,
        HoverTipFactory.FromPower<VenomAmmoPower>(),
        HoverTipFactory.FromPower<PoisonPower>()
    ];

    protected override async Task OnPlay(PlayerChoiceContext choiceContext, CardPlay cardPlay)
    {
        await ChamberManager.ReloadAsync(choiceContext, Owner, DynamicVars["AmmoGain"].IntValue, cardPlay);
        await PowerCmd.Apply<VenomAmmoPower>(choiceContext, Owner.Creature, DynamicVars["VenomAmmoPower"].BaseValue, Owner.Creature, this);
    }

    protected override void OnUpgrade()
    {
        DynamicVars["AmmoGain"].UpgradeValueBy(1m);
        DynamicVars["VenomAmmoPower"].UpgradeValueBy(1m);
    }
}
