using MegaCrit.Sts2.Core.Entities.Powers;

namespace Gunslinger.GunslingerCode.Powers;

public sealed class IncendiaryAmmoPower : GunslingerPower
{
    public const decimal PowderBurnPerShot = 4m;

    public override PowerType Type => PowerType.Buff;
    public override PowerStackType StackType => PowerStackType.Counter;
}
