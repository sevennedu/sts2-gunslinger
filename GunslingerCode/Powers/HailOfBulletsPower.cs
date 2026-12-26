using HarmonyLib;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Commands.Builders;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.Entities.Powers;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.Models;

namespace Gunslinger.GunslingerCode.Powers;

public sealed class HailOfBulletsPower : GunslingerPower
{
    public override PowerType Type => PowerType.Buff;
    public override PowerStackType StackType => PowerStackType.Counter;

    private sealed class Data
    {
        public CardModel? Spreading;
    }

    protected override object InitInternalData() => new Data();

    /// <summary>True while the given card is the attack this power is turning on ALL enemies.</summary>
    public bool IsSpreading(CardModel card) => GetInternalData<Data>().Spreading == card;

    public override Task BeforeAttack(AttackCommand command)
    {
        if (command.Attacker == Owner && Owner.CombatState != null && command.ModelSource is CardModel { Type: CardType.Attack } card)
        {
            GetInternalData<Data>().Spreading = card;
            // the game has no way to change the targets of an attack that is already set up
            Traverse attack = Traverse.Create(command);
            attack.Property("SingleTarget").SetValue(null);
            attack.Property("IsRandomlyTargeted").SetValue(false);
            attack.Field("_combatState").SetValue(Owner.CombatState);
        }
        return Task.CompletedTask;
    }

    public override async Task AfterCardPlayed(PlayerChoiceContext choiceContext, CardPlay cardPlay)
    {
        if (!IsSpreading(cardPlay.Card)) return;
        GetInternalData<Data>().Spreading = null;
        await PowerCmd.ModifyAmount(choiceContext, this, -1m, Owner, null);
    }
}
