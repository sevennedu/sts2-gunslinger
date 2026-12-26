using Gunslinger.GunslingerCode.Mechanics;
using Gunslinger.GunslingerCode.Powers;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.Entities.Creatures;
using MegaCrit.Sts2.Core.Entities.Potions;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.HoverTips;

namespace Gunslinger.GunslingerCode.Potions;

public sealed class GunpowderTonic : GunslingerPotion
{
    public override PotionRarity Rarity => PotionRarity.Uncommon;
    public override PotionUsage Usage => PotionUsage.CombatOnly;
    public override TargetType TargetType => TargetType.Self;

    public override IEnumerable<IHoverTip> ExtraHoverTips =>
    [
        GunslingerTips.Ammo,
        HoverTipFactory.FromPower<PiercingAmmoPower>(),
        HoverTipFactory.FromPower<IncendiaryAmmoPower>(),
        HoverTipFactory.FromPower<PowderBurnPower>()
    ];

    protected override async Task OnUse(PlayerChoiceContext choiceContext, Creature? target)
    {
        await ChamberManager.ReloadAsync(choiceContext, Owner, 0, fullReload: true);
        await PowerCmd.Apply<PiercingAmmoPower>(choiceContext, Owner.Creature, 3m, Owner.Creature, null);
        await PowerCmd.Apply<IncendiaryAmmoPower>(choiceContext, Owner.Creature, 3m, Owner.Creature, null);
    }
}
