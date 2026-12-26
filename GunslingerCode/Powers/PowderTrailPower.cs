using Gunslinger.GunslingerCode.Mechanics;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.Entities.Powers;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;

namespace Gunslinger.GunslingerCode.Powers;

public sealed class PowderTrailPower : GunslingerPower
{
    public override PowerType Type => PowerType.Buff;
    public override PowerStackType StackType => PowerStackType.Counter;

    public override async Task AfterCardPlayed(PlayerChoiceContext choiceContext, CardPlay cardPlay)
    {
        if (!Owner.IsAlive || cardPlay.Card.Owner != Owner.Player) return;
        if (!ChamberManager.DidCardFireLastChamber(cardPlay.Card)) return;
        if (Owner.CombatState == null) return;

        Flash();
        await PowerCmd.Apply<PowderBurnPower>(choiceContext, Owner.CombatState.HittableEnemies, Amount, Owner, null);
    }
}
