using BaseLib.Hooks;
using Gunslinger.GunslingerCode.Mechanics;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.Entities.Creatures;
using MegaCrit.Sts2.Core.Entities.Powers;
using MegaCrit.Sts2.Core.Models;
using MegaCrit.Sts2.Core.ValueProps;

namespace Gunslinger.GunslingerCode.Powers;

public sealed class ConcentratedFirePower : GunslingerPower, IModifyResourceCostInCombat<AmmoResource>
{
    public override PowerType Type => PowerType.Buff;
    public override PowerStackType StackType => PowerStackType.Counter;

    // never past a full cylinder, or a 6-round card could not be played at all
    public decimal ModifyResourceCostInCombat(CardModel card, AmmoResource resource, decimal originalCost) =>
        card.Owner == Owner.Player && originalCost > 0
            ? Math.Max(originalCost, Math.Min(originalCost + 1, ChamberManager.GetMaxAmmo(card.Owner)))
            : originalCost;

    public override decimal ModifyDamageAdditive(
        Creature? target,
        decimal amount,
        ValueProp props,
        Creature? dealer,
        CardModel? cardSource,
        CardPlay? cardPlay)
    {
        return dealer == Owner && props.IsPoweredAttack() && ChamberManager.CostsAmmo(cardSource) ? Amount : 0m;
    }
}
