using Gunslinger.GunslingerCode.Cards;
using Gunslinger.GunslingerCode.Mechanics;
using MegaCrit.Sts2.Core.Commands.Builders;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.Entities.Creatures;
using MegaCrit.Sts2.Core.Entities.Powers;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.Models;
using MegaCrit.Sts2.Core.ValueProps;

namespace Gunslinger.GunslingerCode.Powers;

public sealed class PiercingAmmoPower : GunslingerPower
{
    public const decimal BonusDamagePerShot = 5m;

    public override PowerType Type => PowerType.Buff;
    public override PowerStackType StackType => PowerStackType.Counter;

    private sealed class Data
    {
        public AttackCommand? Attack;
    }

    protected override object InitInternalData() => new Data();

    public override Task BeforeAttack(AttackCommand command)
    {
        if (command.Attacker == Owner) GetInternalData<Data>().Attack = command;
        return Task.CompletedTask;
    }

    public override Task AfterAttack(PlayerChoiceContext choiceContext, AttackCommand command)
    {
        if (command.Attacker == Owner) GetInternalData<Data>().Attack = null;
        return Task.CompletedTask;
    }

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

        // only the first hit: the number on a multi-hit card is per hit, so there it stays without the bonus
        bool firstHit = GetInternalData<Data>().Attack is { } attack && attack.ModelSource == cardSource
            ? !attack.Results.Any()
            : !cardSource!.DynamicVars.ContainsKey("HitCount") && cardSource is not FanTheHammer;
        return firstHit ? BonusDamagePerShot : 0m;
    }
}
