using Gunslinger.GunslingerCode.Mechanics;
using Gunslinger.GunslingerCode.Powers;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.HoverTips;
using MegaCrit.Sts2.Core.Localization.DynamicVars;

namespace Gunslinger.GunslingerCode.Cards;

public sealed class DragonsBreath() : GunslingerCard(1, CardType.Skill, CardRarity.Uncommon, TargetType.Self)
{
    protected override IEnumerable<DynamicVar> CanonicalVars =>
    [
        new DynamicVar("AmmoGain", 2m),
        new PowerVar<IncendiaryAmmoPower>(2m)
    ];

    protected override IEnumerable<IHoverTip> ExtraHoverTips =>
    [
        GunslingerTips.Ammo,
        HoverTipFactory.FromPower<IncendiaryAmmoPower>(),
        HoverTipFactory.FromPower<PowderBurnPower>()
    ];

    protected override async Task OnPlay(PlayerChoiceContext choiceContext, CardPlay cardPlay)
    {
        await ChamberManager.ReloadAsync(choiceContext, Owner, DynamicVars["AmmoGain"].IntValue, cardPlay);
        await PowerCmd.Apply<IncendiaryAmmoPower>(choiceContext, Owner.Creature, DynamicVars["IncendiaryAmmoPower"].BaseValue, Owner.Creature, this);
    }

    protected override void OnUpgrade()
    {
        DynamicVars["AmmoGain"].UpgradeValueBy(1m);
        DynamicVars["IncendiaryAmmoPower"].UpgradeValueBy(1m);
    }
}
