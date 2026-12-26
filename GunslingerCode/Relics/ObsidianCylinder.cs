using Gunslinger.GunslingerCode.Mechanics;
using Gunslinger.GunslingerCode.Powers;
using MegaCrit.Sts2.Core.Combat;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Creatures;
using MegaCrit.Sts2.Core.Entities.Relics;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.HoverTips;

namespace Gunslinger.GunslingerCode.Relics;

public sealed class ObsidianCylinder : GunslingerRelic
{
    public const int BonusCapacity = 2;

    public override RelicRarity Rarity => RelicRarity.Rare;

    protected override IEnumerable<IHoverTip> ExtraHoverTips =>
    [
        GunslingerTips.Ammo,
        HoverTipFactory.FromPower<PiercingAmmoPower>()
    ];

    public override async Task BeforeCombatStartLate()
    {
        await ChamberManager.ReloadAsync(null, Owner, BonusCapacity, triggerHooks: false);
    }

    public override async Task BeforeSideTurnStart(
        PlayerChoiceContext choiceContext,
        CombatSide side,
        IReadOnlyList<Creature> participants,
        ICombatState combatState)
    {
        if (participants.Contains(Owner.Creature) && Owner.PlayerCombatState?.TurnNumber <= 1)
        {
            Flash();
            await PowerCmd.Apply<PiercingAmmoPower>(choiceContext, Owner.Creature, 2m, Owner.Creature, null);
        }
    }
}
