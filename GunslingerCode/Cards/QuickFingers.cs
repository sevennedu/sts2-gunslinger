using Gunslinger.GunslingerCode.Mechanics;
using Gunslinger.GunslingerCode.Powers;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.HoverTips;
using MegaCrit.Sts2.Core.Localization.DynamicVars;
using MegaCrit.Sts2.Core.Models.Powers;

namespace Gunslinger.GunslingerCode.Cards;

public sealed class QuickFingers() : GunslingerCard(0, CardType.Skill, CardRarity.Uncommon, TargetType.Self)
{
    private const int SomeAmmo = 4, LotsOfAmmo = 8;

    protected override bool ShouldGlowGoldInternal => ChamberManager.GetAmmo(Owner) >= SomeAmmo;

    public override IEnumerable<CardKeyword> CanonicalKeywords => [CardKeyword.Exhaust];

    protected override IEnumerable<DynamicVar> CanonicalVars =>
    [
        new CardsVar(1),
        new DynamicVar("Dex", 2m),
        new DynamicVar("BigDex", 4m)
    ];

    protected override IEnumerable<IHoverTip> ExtraHoverTips =>
    [
        GunslingerTips.Ammo,
        HoverTipFactory.FromPower<DexterityPower>()
    ];

    protected override async Task OnPlay(PlayerChoiceContext choiceContext, CardPlay cardPlay)
    {
        int ammo = ChamberManager.GetAmmo(Owner);
        await CardPileCmd.Draw(choiceContext, DynamicVars.Cards.BaseValue, Owner);
        if (ammo >= SomeAmmo)
        {
            decimal dexterity = DynamicVars[ammo >= LotsOfAmmo ? "BigDex" : "Dex"].BaseValue;
            await PowerCmd.Apply<QuickFingersPower>(choiceContext, Owner.Creature, dexterity, Owner.Creature, this);
        }
    }

    protected override void OnUpgrade()
    {
        DynamicVars["Dex"].UpgradeValueBy(1m);
        DynamicVars["BigDex"].UpgradeValueBy(1m);
    }
}
