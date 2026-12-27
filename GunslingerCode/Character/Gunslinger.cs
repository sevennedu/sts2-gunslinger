using BaseLib.Abstracts;
using BaseLib.Extensions;
using BaseLib.Utils.NodeFactories;
using Gunslinger.GunslingerCode.Cards;
using Gunslinger.GunslingerCode.Extensions;
using Gunslinger.GunslingerCode.Relics;
using Godot;
using MegaCrit.Sts2.Core.Entities.Characters;
using MegaCrit.Sts2.Core.Models;
using MegaCrit.Sts2.Core.Nodes.Combat;
using MegaCrit.Sts2.Core.Nodes.RestSite;
using MegaCrit.Sts2.Core.Nodes.Screens.Shops;

namespace Gunslinger.GunslingerCode.Character;

public class Gunslinger : PlaceholderCharacterModel
{
    public const string CharacterId = "Gunslinger";

    public static readonly Color Color = new("E29B38");

    /// <summary>Folder of the look chosen in the mod settings; the classic files have the same names.</summary>
    private static string Look => GunslingerConfig.ClassicLook ? "classic/" : "";

    // BaseLib converts only the scenes of the look in use when the game starts, but the player can switch later.
    public Gunslinger()
    {
        foreach (var look in new[] { "", "classic/" })
        {
            (look + "gunslinger_visuals.tscn").ScenePath().RegisterSceneForConversion<NCreatureVisuals>();
            (look + "gunslinger_rest.tscn").ScenePath().RegisterSceneForConversion<NRestSiteCharacter>();
            (look + "gunslinger_merchant.tscn").ScenePath().RegisterSceneForConversion<NMerchantCharacter>();
        }
    }

    public override Color NameColor => Color;
    public override CharacterGender Gender => CharacterGender.Masculine;
    public override int StartingHp => 72;
    public override int StartingGold => 99;

    public override IEnumerable<CardModel> StartingDeck =>
    [
        ModelDb.Card<GunStrike>(),
        ModelDb.Card<GunStrike>(),
        ModelDb.Card<GunStrike>(),
        ModelDb.Card<GunStrike>(),
        ModelDb.Card<TakeCover>(),
        ModelDb.Card<TakeCover>(),
        ModelDb.Card<TakeCover>(),
        ModelDb.Card<TakeCover>(),
        ModelDb.Card<FanShot>(),
        ModelDb.Card<QuickReload>()
    ];

    public override IReadOnlyList<RelicModel> StartingRelics =>
    [
        ModelDb.Relic<BrassPeacemaker>()
    ];

    public override CardPoolModel CardPool => ModelDb.CardPool<GunslingerCardPool>();
    public override RelicPoolModel RelicPool => ModelDb.RelicPool<GunslingerRelicPool>();
    public override PotionPoolModel PotionPool => ModelDb.PotionPool<GunslingerPotionPool>();

    public override string CustomVisualPath => (Look + "gunslinger_visuals.tscn").ScenePath();
    public override string CustomRestSiteAnimPath => (Look + "gunslinger_rest.tscn").ScenePath();
    public override string CustomMerchantAnimPath => (Look + "gunslinger_merchant.tscn").ScenePath();

    // The scene's AnimationPlayer starts in Idle and returns to it by itself after every other animation except Dead.
    public override NCreatureVisuals? CreateCustomVisuals() =>
        NodeFactory<NCreatureVisuals>.CreateFromScene(CustomVisualPath);

    public override Control CustomIcon
    {
        get
        {
            var icon = NodeFactory<Control>.CreateFromResource(CustomIconTexturePath);
            icon.SetAnchorsAndOffsetsPreset(Control.LayoutPreset.FullRect);
            return icon;
        }
    }

    public override string CustomIconTexturePath => (Look + "character_icon_gunslinger.png").CharacterUiPath();
    public override string CustomIconOutlineTexturePath => (Look + "character_icon_gunslinger_outline.png").CharacterUiPath();
    public override string CustomCharacterSelectIconPath => (Look + "char_select_gunslinger.png").CharacterUiPath();
    public override string CustomCharacterSelectLockedIconPath => (Look + "char_select_gunslinger_locked.png").CharacterUiPath();
    public override string CustomCharacterSelectBg => (Look + "gunslinger_select_bg.tscn").ScenePath();
    public override string CustomEnergyCounterPath => "gunslinger_energy_counter.tscn".ScenePath();
    public override Color EnergyLabelOutlineColor => new("0C2F39");
    public override string CustomMapMarkerPath => (Look + "map_marker_gunslinger.png").CharacterUiPath();
}
