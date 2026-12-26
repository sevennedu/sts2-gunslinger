using Gunslinger.GunslingerCode.Mechanics;
using MegaCrit.Sts2.Core.Combat;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Creatures;
using MegaCrit.Sts2.Core.Entities.Powers;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.ValueProps;

namespace Gunslinger.GunslingerCode.Powers;

public sealed class GatlingPower : GunslingerPower
{
    public override PowerType Type => PowerType.Buff;
    public override PowerStackType StackType => PowerStackType.Counter;

    public override async Task BeforeSideTurnEnd(PlayerChoiceContext choiceContext, CombatSide side, IEnumerable<Creature> participants)
    {
        int damage = ChamberManager.GetAmmo(Owner.Player) * Amount;
        if (!Owner.IsAlive || !participants.Contains(Owner) || damage <= 0 || Owner.CombatState == null) return;

        Flash();
        await CreatureCmd.Damage(choiceContext, Owner.CombatState.HittableEnemies.ToList(), damage, ValueProp.Unpowered, Owner);
    }
}
