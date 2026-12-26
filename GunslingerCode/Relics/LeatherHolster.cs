using Gunslinger.GunslingerCode.Cards;
using MegaCrit.Sts2.Core.Entities.Players;
using MegaCrit.Sts2.Core.Entities.Relics;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.HoverTips;

namespace Gunslinger.GunslingerCode.Relics;

public sealed class LeatherHolster : GunslingerRelic
{
    public override RelicRarity Rarity => RelicRarity.Uncommon;

    protected override IEnumerable<IHoverTip> ExtraHoverTips =>
    [
        HoverTipFactory.FromCard<HairTrigger>()
    ];

    public override async Task AfterPlayerTurnStart(PlayerChoiceContext choiceContext, Player player)
    {
        if (player != Owner || Owner.PlayerCombatState?.TurnNumber > 1 || Owner.Creature.CombatState == null) return;

        Flash();
        await HairTrigger.CreateInHandAsync(Owner, 1, Owner.Creature.CombatState);
    }
}
