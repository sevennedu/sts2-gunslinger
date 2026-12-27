using MegaCrit.Sts2.Core.Models;
using Gunslinger.GunslingerCode.Mechanics;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.Entities.Relics;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.HoverTips;

namespace Gunslinger.GunslingerCode.Relics;

public class BrassPeacemaker : GunslingerRelic
{
    public override RelicRarity Rarity => RelicRarity.Starter;

    /// <summary>Energy gained and cards drawn by the first Last Chamber each turn.</summary>
    protected virtual int Reward => 1;

    // without it, the Touch of Orobas would trade this relic for a useless Circlet
    public override RelicModel? GetUpgradeReplacement() => ModelDb.Relic<GoldenPeacemaker>();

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
        await PlayerCmd.GainEnergy(Reward, Owner);
        await CardPileCmd.Draw(choiceContext, Reward, Owner);
    }
}
