using Gunslinger.GunslingerCode.Mechanics;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.Entities.Relics;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.HoverTips;
using MegaCrit.Sts2.Core.Localization.DynamicVars;
using MegaCrit.Sts2.Core.ValueProps;

namespace Gunslinger.GunslingerCode.Relics;

public sealed class GoldenBullet : GunslingerRelic
{
    public override RelicRarity Rarity => RelicRarity.Rare;

    protected override IEnumerable<DynamicVar> CanonicalVars =>
    [
        new DamageVar(5m, ValueProp.Unpowered)
    ];

    protected override IEnumerable<IHoverTip> ExtraHoverTips =>
    [
        GunslingerTips.LastChamber
    ];

    public override async Task AfterCardPlayed(PlayerChoiceContext choiceContext, CardPlay cardPlay)
    {
        if (cardPlay.Card.Owner != Owner || !Owner.Creature.IsAlive || Owner.Creature.CombatState == null) return;
        if (!ChamberManager.DidCardFireLastChamber(cardPlay.Card)) return;

        Flash();
        var damage = DynamicVars.Damage;
        await CreatureCmd.Damage(choiceContext, Owner.Creature.CombatState.HittableEnemies, damage.BaseValue, damage.Props, Owner.Creature);
    }
}
