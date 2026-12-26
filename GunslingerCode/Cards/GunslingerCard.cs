using BaseLib.Abstracts;
using BaseLib.Extensions;
using BaseLib.Utils;
using Gunslinger.GunslingerCode.Character;
using Gunslinger.GunslingerCode.Extensions;
using Gunslinger.GunslingerCode.Mechanics;
using MegaCrit.Sts2.Core.Entities.Cards;

namespace Gunslinger.GunslingerCode.Cards;

/// <summary>
/// Base class for all Gunslinger cards, supporting custom Ammo costs, Last Chamber / Empty Cylinder gold glow cues, and custom portrait loading.
/// </summary>
[Pool(typeof(GunslingerCardPool))]
public abstract class GunslingerCard : CustomCardModel
{
    protected GunslingerCard(
        int cost,
        CardType type,
        CardRarity rarity,
        TargetType target,
        int ammoCost = -1,
        bool showInCardLibrary = true)
        : base(cost, type, rarity, target, showInCardLibrary)
    {
        if (ammoCost == int.MinValue)
        {
            CustomResources<AmmoResource>.SetXCost(this);
        }
        else if (ammoCost >= 0)
        {
            CustomResources<AmmoResource>.SetCanonicalCost(this, ammoCost);
        }
    }

    /// <summary>
    /// Override to true on cards that have a [Last Chamber / Última Bala] bonus so they glow gold when playing them will empty the cylinder!
    /// </summary>
    protected virtual bool GlowOnLastChamber => false;

    /// <summary>
    /// Override to true on cards that have an [Empty Cylinder / Tambor Vazio] bonus so they glow gold at 0 Ammo!
    /// </summary>
    protected virtual bool GlowOnEmptyCylinder => false;

    protected bool WasLastChamber => ChamberManager.DidCardFireLastChamber(this);

    protected bool IsCylinderEmpty => Owner != null && ChamberManager.IsEmpty(Owner);

    protected override bool ShouldGlowGoldInternal =>
        (GlowOnLastChamber && ChamberManager.WillCardEmptyCylinder(this)) ||
        (GlowOnEmptyCylinder && IsCylinderEmpty);

    protected override string PortraitPngPath => $"{Id.Entry.RemovePrefix().ToLowerInvariant()}.png".BigCardImagePath();
    public override string PortraitPath => $"{Id.Entry.RemovePrefix().ToLowerInvariant()}.png".CardImagePath();
    public override string BetaPortraitPath => $"beta/{Id.Entry.RemovePrefix().ToLowerInvariant()}.png".CardImagePath();
}
