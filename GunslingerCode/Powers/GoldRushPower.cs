using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Players;
using MegaCrit.Sts2.Core.Entities.Powers;

namespace Gunslinger.GunslingerCode.Powers;

public sealed class GoldRushPower : GunslingerPower
{
    public override PowerType Type => PowerType.Buff;
    public override PowerStackType StackType => PowerStackType.Counter;

    public override async Task AfterEnergyReset(Player player)
    {
        if (player != Owner.Player || !Owner.IsAlive) return;

        Flash();
        await PlayerCmd.GainEnergy(Amount, player);
    }
}
