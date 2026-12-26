using Gunslinger.GunslingerCode.Cards;
using Gunslinger.GunslingerCode.Mechanics;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Players;
using MegaCrit.Sts2.Core.Entities.Powers;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;

namespace Gunslinger.GunslingerCode.Powers;

public sealed class GunslingerFormPower : GunslingerPower
{
    public override PowerType Type => PowerType.Buff;
    public override PowerStackType StackType => PowerStackType.Counter;

    public override async Task AfterPlayerTurnStart(PlayerChoiceContext choiceContext, Player player)
    {
        if (player != Owner.Player || !Owner.IsAlive || Owner.CombatState == null) return;

        Flash();
        int stacks = Math.Max(1, Amount);
        await ChamberManager.ReloadAsync(choiceContext, player, 2 * stacks);
        await HairTrigger.CreateInHandAsync(player, stacks, Owner.CombatState);
        await PowerCmd.Apply<PiercingAmmoPower>(choiceContext, Owner, stacks, Owner, null);
        await PowerCmd.Apply<IncendiaryAmmoPower>(choiceContext, Owner, stacks, Owner, null);
    }
}
