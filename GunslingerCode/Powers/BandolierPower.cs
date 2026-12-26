using Gunslinger.GunslingerCode.Mechanics;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Players;
using MegaCrit.Sts2.Core.Entities.Powers;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.ValueProps;

namespace Gunslinger.GunslingerCode.Powers;

public sealed class BandolierPower : GunslingerPower
{
    public const decimal BigCylinderBlock = 5m;

    public override PowerType Type => PowerType.Buff;
    public override PowerStackType StackType => PowerStackType.Counter;

    public override async Task AfterPlayerTurnStart(PlayerChoiceContext choiceContext, Player player)
    {
        if (player != Owner.Player || !Owner.IsAlive) return;

        Flash();
        await ChamberManager.ReloadAsync(choiceContext, player, 1);
        if (ChamberManager.GetAmmo(player) > AmmoResource.DefaultCylinderCapacity)
            await CreatureCmd.GainBlock(Owner, BigCylinderBlock, ValueProp.Unpowered, null);
    }
}
