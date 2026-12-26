using MegaCrit.Sts2.Core.HoverTips;
using MegaCrit.Sts2.Core.Localization;

namespace Gunslinger.GunslingerCode.Mechanics;

/// <summary>
/// Factory for the Gunslinger's custom mechanic hover tooltips.
/// </summary>
public static class GunslingerTips
{
    public static IHoverTip Ammo => new HoverTip(
        new LocString("static_hover_tips", "GUNSLINGER-AMMO.title"),
        new LocString("static_hover_tips", "GUNSLINGER-AMMO.description"));

    public static IHoverTip LastChamber => new HoverTip(
        new LocString("static_hover_tips", "GUNSLINGER-LAST_CHAMBER.title"),
        new LocString("static_hover_tips", "GUNSLINGER-LAST_CHAMBER.description"));

    public static IHoverTip EmptyCylinder => new HoverTip(
        new LocString("static_hover_tips", "GUNSLINGER-EMPTY_CYLINDER.title"),
        new LocString("static_hover_tips", "GUNSLINGER-EMPTY_CYLINDER.description"));
}
