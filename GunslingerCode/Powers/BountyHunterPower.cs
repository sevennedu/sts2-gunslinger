using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Players;
using MegaCrit.Sts2.Core.Entities.Powers;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;

namespace Gunslinger.GunslingerCode.Powers;

public sealed class BountyHunterPower : GunslingerPower
{
    public override PowerType Type => PowerType.Buff;
    public override PowerStackType StackType => PowerStackType.Counter;

    public override async Task AfterPlayerTurnStart(PlayerChoiceContext choiceContext, Player player)
    {
        if (player != Owner.Player || !Owner.IsAlive || Owner.CombatState == null) return;

        Flash();
        await PowerCmd.Apply<BountyMarkPower>(choiceContext, Owner.CombatState.HittableEnemies, Amount, Owner, null);
    }
}
