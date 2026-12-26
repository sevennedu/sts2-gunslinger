using MegaCrit.Sts2.Core.Entities.Powers;

namespace Gunslinger.GunslingerCode.Powers;

public sealed class CryoAmmoPower : GunslingerPower
{
    public const decimal WeakPerShot = 1m;

    public override PowerType Type => PowerType.Buff;
    public override PowerStackType StackType => PowerStackType.Counter;
}
