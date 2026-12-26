using Gunslinger.GunslingerCode.Mechanics;
using Gunslinger.GunslingerCode.Powers;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.HoverTips;
using MegaCrit.Sts2.Core.Localization.DynamicVars;
using MegaCrit.Sts2.Core.Nodes.Vfx;

namespace Gunslinger.GunslingerCode.Cards;

public sealed class BandolierCard() : GunslingerCard(1, CardType.Power, CardRarity.Uncommon, TargetType.Self)
{
    protected override IEnumerable<DynamicVar> CanonicalVars =>
    [
        new PowerVar<BandolierPower>(2m)
    ];

    protected override IEnumerable<IHoverTip> ExtraHoverTips =>
    [
        GunslingerTips.Ammo,
        HoverTipFactory.FromPower<BandolierPower>()
    ];

    protected override async Task OnPlay(PlayerChoiceContext choiceContext, CardPlay cardPlay)
    {
        NPowerUpVfx.CreateNormal(Owner.Creature);
        int amount = DynamicVars["BandolierPower"].IntValue;
        await PowerCmd.Apply<BandolierPower>(choiceContext, Owner.Creature, amount, Owner.Creature, this);
        await ChamberManager.ReloadAsync(choiceContext, Owner, amount, cardPlay);
    }

    protected override void OnUpgrade()
    {
        DynamicVars["BandolierPower"].UpgradeValueBy(1m);
    }
}
