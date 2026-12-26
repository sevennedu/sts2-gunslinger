using Gunslinger.GunslingerCode.Cards;
using Gunslinger.GunslingerCode.Potions;
using Gunslinger.GunslingerCode.Relics;
using MegaCrit.Sts2.Core.Models;
using MegaCrit.Sts2.Core.Nodes.Screens.Timeline;
using MegaCrit.Sts2.Core.Timeline;

namespace Gunslinger.GunslingerCode.Timeline;

/// <summary>
/// The Gunslinger's unlock track. Numbering follows the base characters: 2-4 are Act bosses, 5 Elites, 6 Bosses, 7 Ascension 1.
/// EraPosition only has to be unique inside an era; 70+ keeps clear of the base game's slots.
/// </summary>
public abstract class GunslingerEpoch : EpochModel
{
    public override string StoryId => "Gunslinger";
}

/// <summary>Beat Act 1</summary>
public sealed class Gunslinger2Epoch : GunslingerEpoch
{
    public override string Id => "GUNSLINGER2_EPOCH";
    public override EpochEra Era => EpochEra.Invitation6;
    public override int EraPosition => 72;

    public static List<CardModel> Cards => [ModelDb.Card<TracerRound>(), ModelDb.Card<DeadOrAlive>(), ModelDb.Card<DeadMansHand>()];

    public override string UnlockText => CreateCardUnlockText(Cards);

    public override void QueueUnlocks() => NTimelineScreen.Instance.QueueCardUnlock(Cards);
}

/// <summary>Beat Act 2</summary>
public sealed class Gunslinger3Epoch : GunslingerEpoch
{
    public override string Id => "GUNSLINGER3_EPOCH";
    public override EpochEra Era => EpochEra.Invitation3;
    public override int EraPosition => 73;

    public static List<RelicModel> Relics => [ModelDb.Relic<LuckySpur>(), ModelDb.Relic<WantedPoster>(), ModelDb.Relic<LeatherHolster>()];

    public override string UnlockText => CreateRelicUnlockText(Relics);

    public override void QueueUnlocks() => NTimelineScreen.Instance.QueueRelicUnlock(Relics);
}

/// <summary>Beat Act 3</summary>
public sealed class Gunslinger4Epoch : GunslingerEpoch
{
    public override string Id => "GUNSLINGER4_EPOCH";
    public override EpochEra Era => EpochEra.Flourish2;
    public override int EraPosition => 74;

    public static List<PotionModel> Potions => [ModelDb.Potion<SnakeOil>(), ModelDb.Potion<GunpowderTonic>(), ModelDb.Potion<LiquidDynamite>()];

    public override string UnlockText => CreatePotionUnlockText(Potions);

    public override void QueueUnlocks() => NTimelineScreen.Instance.QueuePotionUnlock(Potions);
}

/// <summary>Defeat 15 Elites</summary>
public sealed class Gunslinger5Epoch : GunslingerEpoch
{
    public override string Id => "GUNSLINGER5_EPOCH";
    public override EpochEra Era => EpochEra.Invitation6;
    public override int EraPosition => 75;

    public static List<CardModel> Cards => [ModelDb.Card<PowderKeg>(), ModelDb.Card<ExplosiveShell>(), ModelDb.Card<Hellfire>()];

    public override string UnlockText => CreateCardUnlockText(Cards);

    public override void QueueUnlocks() => NTimelineScreen.Instance.QueueCardUnlock(Cards);
}

/// <summary>Defeat 15 Bosses</summary>
public sealed class Gunslinger6Epoch : GunslingerEpoch
{
    public override string Id => "GUNSLINGER6_EPOCH";
    public override EpochEra Era => EpochEra.Peace0;
    public override int EraPosition => 76;

    public static List<RelicModel> Relics => [ModelDb.Relic<ObsidianCylinder>(), ModelDb.Relic<Tinderbox>(), ModelDb.Relic<GoldenBullet>()];

    public override string UnlockText => CreateRelicUnlockText(Relics);

    public override void QueueUnlocks() => NTimelineScreen.Instance.QueueRelicUnlock(Relics);
}

/// <summary>Win on Ascension 1</summary>
public sealed class Gunslinger7Epoch : GunslingerEpoch
{
    public override string Id => "GUNSLINGER7_EPOCH";
    public override EpochEra Era => EpochEra.Peace0;
    public override int EraPosition => 77;

    public static List<CardModel> Cards => [ModelDb.Card<TripleBurst>(), ModelDb.Card<PowderTrail>(), ModelDb.Card<Desperado>()];

    public override string UnlockText => CreateCardUnlockText(Cards);

    public override void QueueUnlocks() => NTimelineScreen.Instance.QueueCardUnlock(Cards);
}

public sealed class GunslingerStory : StoryModel
{
    public const string StoryId = "GUNSLINGER";

    protected override string Id => StoryId;

    public override EpochModel[] Epochs =>
    [
        new Gunslinger4Epoch(),
        new Gunslinger3Epoch(),
        new Gunslinger2Epoch(),
        new Gunslinger5Epoch(),
        new Gunslinger6Epoch(),
        new Gunslinger7Epoch()
    ];
}
