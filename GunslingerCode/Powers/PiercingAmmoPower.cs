using Gunslinger.GunslingerCode.Mechanics;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.Entities.Creatures;
using MegaCrit.Sts2.Core.Entities.Powers;
using MegaCrit.Sts2.Core.Models;
using MegaCrit.Sts2.Core.ValueProps;

namespace Gunslinger.GunslingerCode.Powers;

public sealed class PiercingAmmoPower : GunslingerPower
{
    public const decimal BonusDamagePerShot = 5m;

    public override PowerType Type => PowerType.Buff;
    public override PowerStackType StackType => PowerStackType.Counter;

    public override decimal ModifyDamageAdditive(
        Creature? target,
        decimal amount,
        ValueProp props,
        Creature? dealer,
        CardModel? cardSource,
        CardPlay? cardPlay)
    {
        if (dealer != Owner || Amount <= 0) return 0m;
        if (!props.IsPoweredAttack()) return 0m;
        if (!ChamberManager.CostsAmmo(cardSource)) return 0m;

        return BonusDamagePerShot;
    }
}
