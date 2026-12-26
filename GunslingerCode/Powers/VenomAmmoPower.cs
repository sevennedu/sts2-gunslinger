using MegaCrit.Sts2.Core.Entities.Powers;

namespace Gunslinger.GunslingerCode.Powers;

public sealed class VenomAmmoPower : GunslingerPower
{
    public const decimal PoisonPerShot = 4m;

    public override PowerType Type => PowerType.Buff;
    public override PowerStackType StackType => PowerStackType.Counter;
}
