using Gunslinger.GunslingerCode.Mechanics;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.Entities.Relics;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.HoverTips;

namespace Gunslinger.GunslingerCode.Relics;

public sealed class BrassPeacemaker : GunslingerRelic
{
    public override RelicRarity Rarity => RelicRarity.Starter;

    protected override IEnumerable<IHoverTip> ExtraHoverTips =>
    [
        GunslingerTips.Ammo,
        GunslingerTips.LastChamber
    ];

    public override async Task BeforeCombatStart()
    {
        Flash();
        await ChamberManager.ReloadAsync(null, Owner, 0, fullReload: true, triggerHooks: false);
    }

    public override async Task AfterCardPlayed(PlayerChoiceContext choiceContext, CardPlay cardPlay)
    {
        if (cardPlay.Card.Owner != Owner || !Owner.Creature.IsAlive) return;
        if (!ChamberManager.DidCardFireLastChamber(cardPlay.Card)) return;

        var res = ChamberManager.GetResource(Owner);
        if (res == null || res.BrassPeacemakerTriggeredThisTurn) return;

        res.BrassPeacemakerTriggeredThisTurn = true;
        Flash();
        await PlayerCmd.GainEnergy(1m, Owner);
        await CardPileCmd.Draw(choiceContext, 1m, Owner);
    }
}
