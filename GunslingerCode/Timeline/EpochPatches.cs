using System.Collections;
using Gunslinger.GunslingerCode.Extensions;
using HarmonyLib;
using MegaCrit.Sts2.Core.Entities.Players;
using MegaCrit.Sts2.Core.Models;
using MegaCrit.Sts2.Core.Rooms;
using MegaCrit.Sts2.Core.Saves;
using MegaCrit.Sts2.Core.Saves.Managers;
using MegaCrit.Sts2.Core.Saves.Runs;
using MegaCrit.Sts2.Core.Timeline;
using MegaCrit.Sts2.Core.Timeline.Epochs;

namespace Gunslinger.GunslingerCode.Timeline;

/// <summary>
/// The game builds its epoch tables from a compile-time list and BaseLib has no custom epoch support, so they are extended here.
/// </summary>
public static class EpochRegistry
{
    private static readonly GunslingerEpoch[] Epochs =
    [
        new Gunslinger2Epoch(),
        new Gunslinger3Epoch(),
        new Gunslinger4Epoch(),
        new Gunslinger5Epoch(),
        new Gunslinger6Epoch(),
        new Gunslinger7Epoch()
    ];

    /// <summary>Must run from the mod initializer, before the save file and the multiplayer id cache are loaded.</summary>
    public static void Register()
    {
        var all = (IList)StaticField(typeof(EpochModel), "_allEpochs");
        var idToType = (IDictionary)StaticField(typeof(EpochModel), "_epochTypeDictionary");
        var typeToId = (IDictionary)StaticField(typeof(EpochModel), "_typeToIdDictionary");

        foreach (var epoch in Epochs)
        {
            all.Add(epoch.GetType());
            idToType[epoch.Id] = epoch.GetType();
            typeToId[epoch.GetType()] = epoch.Id;
        }

        // Lazily rebuilt from _allEpochs on next use.
        AccessTools.Field(typeof(EpochModel), "_allEpochIds").SetValue(null, null);
        AccessTools.Field(typeof(EpochModel), "_epochIdsHashSet").SetValue(null, null);

        ((IDictionary)StaticField(typeof(StoryModel), "_storyTypeDictionary"))[GunslingerStory.StoryId] = typeof(GunslingerStory);
    }

    public static EpochModel[] AppendTo(EpochModel[] expansion) => [.. expansion, .. Epochs];

    private static object StaticField(Type type, string name) =>
        AccessTools.Field(type, name)?.GetValue(null) ?? throw new MissingFieldException(type.Name, name);
}

/// <summary>Neow's epoch opens the slots, as it does for the Ironclad. Saves that already revealed it get them on load.</summary>
[HarmonyPatch(typeof(NeowEpoch), nameof(NeowEpoch.GetTimelineExpansion))]
internal static class TimelineSlotsPatch
{
    [HarmonyPostfix]
    private static void Postfix(ref EpochModel[] __result) => __result = EpochRegistry.AppendTo(__result);
}

/// <summary>One method per getter: Harmony merges two targets on the same method and patches only one.</summary>
[HarmonyPatch(typeof(EpochModel))]
internal static class EpochPortraitPatch
{
    [HarmonyPostfix]
    [HarmonyPatch("PackedPortraitPath", MethodType.Getter)]
    private static void Packed(EpochModel __instance, ref string __result) => UseOwnPortrait(__instance, ref __result);

    [HarmonyPostfix]
    [HarmonyPatch("RealPortraitPath", MethodType.Getter)]
    private static void Real(EpochModel __instance, ref string __result) => UseOwnPortrait(__instance, ref __result);

    private static void UseOwnPortrait(EpochModel __instance, ref string __result)
    {
        if (__instance is GunslingerEpoch) __result = $"timeline/{__instance.Id.ToLowerInvariant()}.png".ImagePath();
    }
}

/// <summary>BaseLib skips these checks for custom characters; postfixes still run after a skipped original.</summary>
[HarmonyPatch(typeof(ProgressSaveManager))]
internal static class EpochProgressPatches
{
    private const int KillsRequired = 15;

    [HarmonyPostfix]
    [HarmonyPatch("ObtainCharUnlockEpoch")]
    private static void AfterActBoss(ProgressSaveManager __instance, Player localPlayer, int act)
    {
        if (localPlayer.Character is not Character.Gunslinger) return;

        GunslingerEpoch? epoch = act switch
        {
            0 => new Gunslinger2Epoch(),
            1 => new Gunslinger3Epoch(),
            2 => new Gunslinger4Epoch(),
            _ => null
        };
        if (epoch != null) ObtainMidRun(__instance, epoch, localPlayer);
    }

    [HarmonyPostfix]
    [HarmonyPatch("CheckFifteenElitesDefeatedEpoch")]
    private static void AfterElite(ProgressSaveManager __instance, Player localPlayer) =>
        ObtainForKills(__instance, new Gunslinger5Epoch(), localPlayer, RoomType.Elite);

    [HarmonyPostfix]
    [HarmonyPatch("CheckFifteenBossesDefeatedEpoch")]
    private static void AfterBoss(ProgressSaveManager __instance, Player localPlayer) =>
        ObtainForKills(__instance, new Gunslinger6Epoch(), localPlayer, RoomType.Boss);

    [HarmonyPostfix]
    [HarmonyPatch("CheckAscensionOneCompleted")]
    private static void AfterVictory(ProgressSaveManager __instance, SerializablePlayer serializablePlayer, SerializableRun serializableRun)
    {
        if (serializableRun.Ascension != 1) return;
        if (serializablePlayer.CharacterId != ModelDb.Character<Character.Gunslinger>().Id) return;

        AccessTools.Method(typeof(ProgressSaveManager), "TryObtainEpochPostRun")
            .Invoke(__instance, [new Gunslinger7Epoch(), serializablePlayer, serializableRun]);
    }

    private static void ObtainForKills(ProgressSaveManager manager, GunslingerEpoch epoch, Player player, RoomType roomType)
    {
        if (player.Character is not Character.Gunslinger) return;

        var encounters = ModelDb.AllEncounters.Where(e => e.RoomType == roomType).Select(e => e.Id).ToHashSet();
        int wins = manager.Progress.EncounterStats.Values
            .Where(stats => encounters.Contains(stats.Id))
            .SelectMany(stats => stats.FightStats)
            .Where(fight => fight.Character == player.Character.Id)
            .Sum(fight => fight.Wins);

        if (wins >= KillsRequired) ObtainMidRun(manager, epoch, player);
    }

    private static void ObtainMidRun(ProgressSaveManager manager, GunslingerEpoch epoch, Player player) =>
        AccessTools.Method(typeof(ProgressSaveManager), "TryObtainEpochMidRun").Invoke(manager, [epoch, player]);
}
