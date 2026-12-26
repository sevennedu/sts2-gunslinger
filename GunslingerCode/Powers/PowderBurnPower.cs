using MegaCrit.Sts2.Core.Combat;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.Entities.Creatures;
using MegaCrit.Sts2.Core.Entities.Powers;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.Helpers;
using MegaCrit.Sts2.Core.Models;
using MegaCrit.Sts2.Core.Nodes.Rooms;
using MegaCrit.Sts2.Core.Nodes.Vfx;
using MegaCrit.Sts2.Core.ValueProps;

namespace Gunslinger.GunslingerCode.Powers;

public sealed class PowderBurnPower : GunslingerPower
{
    public override PowerType Type => PowerType.Debuff;
    public override PowerStackType StackType => PowerStackType.Counter;

    public override async Task BeforeSideTurnEnd(
        PlayerChoiceContext choiceContext,
        CombatSide side,
        IEnumerable<Creature> participants)
    {
        if (!Owner.IsAlive || !participants.Contains(Owner) || Amount <= 0) return;

        Flash();
        int dmg = Amount;
        NCombatRoom.Instance?.CombatVfxContainer.AddChildSafely(NGroundFireVfx.Create(Owner));
        await CreatureCmd.Damage(
            choiceContext,
            Owner,
            dmg,
            ValueProp.Unblockable | ValueProp.Unpowered,
            null,
            null);

        if (Owner.IsAlive)
        {
            int decay = Math.Max(1, dmg - dmg / 2);
            await PowerCmd.ModifyAmount(choiceContext, this, -decay, null, null);
        }
    }

    public async Task DetonateFromLastChamberAsync(
        PlayerChoiceContext choiceContext,
        Creature shooter,
        CardModel cardSource,
        CardPlay? cardPlay)
    {
        if (!Owner.IsAlive || Amount <= 0) return;

        Flash();
        int blastDamage = Amount * 2;
        NCombatRoom.Instance?.CombatVfxContainer.AddChildSafely(NGroundFireVfx.Create(Owner));
        await CreatureCmd.Damage(
            choiceContext,
            Owner,
            blastDamage,
            ValueProp.Unblockable | ValueProp.Unpowered,
            shooter,
            cardSource,
            cardPlay);

        if (Owner.IsAlive)
        {
            await PowerCmd.Remove(this);
        }
    }
}
