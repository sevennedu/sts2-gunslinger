using Gunslinger.GunslingerCode.Mechanics;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.Entities.Powers;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;

namespace Gunslinger.GunslingerCode.Powers;

public sealed class HotBarrelPower : GunslingerPower
{
    public override PowerType Type => PowerType.Buff;
    public override PowerStackType StackType => PowerStackType.Counter;

    public override async Task AfterCardPlayed(PlayerChoiceContext choiceContext, CardPlay cardPlay)
    {
        if (Owner.Player == null || !Owner.IsAlive || cardPlay.Card.Owner != Owner.Player) return;
        if (ChamberManager.AmmoSpentOn(cardPlay.Card) < LeadFrenzyPower.BigShot) return;
        if (ChamberManager.GetResource(Owner.Player) is not { HotBarrelTriggeredThisTurn: false } ammo) return;

        ammo.HotBarrelTriggeredThisTurn = true;
        Flash();
        await PlayerCmd.GainEnergy(Amount, Owner.Player);
    }
}
