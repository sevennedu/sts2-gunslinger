using Gunslinger.GunslingerCode.Mechanics;
using Gunslinger.GunslingerCode.Powers;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.HoverTips;
using MegaCrit.Sts2.Core.Localization.DynamicVars;
using MegaCrit.Sts2.Core.ValueProps;

namespace Gunslinger.GunslingerCode.Cards;

/// <summary>The only Ancient card left for the Dusty Tome to give.</summary>
public sealed class SeventhBullet() : GunslingerCard(2, CardType.Attack, CardRarity.Ancient, TargetType.AllEnemies, ammoCost: 1)
{
    protected override IEnumerable<DynamicVar> CanonicalVars =>
    [
        new DamageVar(20m, ValueProp.Move),
        new DynamicVar("Rounds", 1m)
    ];

    protected override IEnumerable<IHoverTip> ExtraHoverTips =>
    [
        GunslingerTips.Ammo,
        HoverTipFactory.FromPower<PiercingAmmoPower>(),
        HoverTipFactory.FromPower<IncendiaryAmmoPower>(),
        HoverTipFactory.FromPower<VenomAmmoPower>(),
        HoverTipFactory.FromPower<CryoAmmoPower>(),
        HoverTipFactory.FromPower<StormAmmoPower>()
    ];

    protected override async Task OnPlay(PlayerChoiceContext choiceContext, CardPlay cardPlay)
    {
        await ShootAsync(choiceContext, cardPlay);
        await ChamberManager.LoadEachSpecialRoundAsync(choiceContext, Owner, DynamicVars["Rounds"].BaseValue, this);
    }

    protected override void OnUpgrade()
    {
        DynamicVars.Damage.UpgradeValueBy(8m);
    }
}
