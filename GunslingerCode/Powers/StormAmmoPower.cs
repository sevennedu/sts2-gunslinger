using MegaCrit.Sts2.Core.Entities.Powers;

namespace Gunslinger.GunslingerCode.Powers;

public sealed class StormAmmoPower : GunslingerPower
{
    public const decimal DamagePerShot = 6m;

    public override PowerType Type => PowerType.Buff;
    public override PowerStackType StackType => PowerStackType.Counter;
}
