using HarmonyLib;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.Localization;

namespace Gunslinger.GunslingerCode.Mechanics;

[HarmonyPatch("MegaCrit.Sts2.Core.Entities.Cards.UnplayableReasonExtensions", "GetPlayerDialogueLine")]
public static class NotEnoughAmmoLine
{
    // The game has no line for an unknown reason; when Energy is missing too, its own line stays.
    private static void Postfix(UnplayableReason reason, ref LocString? __result)
    {
        if (__result == null && reason.HasFlag(AmmoResource.NotEnoughAmmo))
            __result = new LocString("combat_messages", "GUNSLINGER-NOT_ENOUGH_AMMO");
    }
}

[HarmonyPatch("MegaCrit.Sts2.Core.Entities.Cards.UnplayableReasonExtensions", "HasResourceCostReason")]
public static class NotEnoughAmmoIsCost
{
    private static void Postfix(UnplayableReason reason, ref bool __result) =>
        __result |= reason.HasFlag(AmmoResource.NotEnoughAmmo);
}
