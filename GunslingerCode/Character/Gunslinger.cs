using BaseLib.Abstracts;
using BaseLib.Utils.NodeFactories;
using Gunslinger.GunslingerCode.Cards;
using Gunslinger.GunslingerCode.Extensions;
using Gunslinger.GunslingerCode.Relics;
using Godot;
using MegaCrit.Sts2.Core.Entities.Characters;
using MegaCrit.Sts2.Core.Models;
using MegaCrit.Sts2.Core.Nodes.Combat;

namespace Gunslinger.GunslingerCode.Character;

public class Gunslinger : PlaceholderCharacterModel
{
    public const string CharacterId = "Gunslinger";

    public static readonly Color Color = new("E29B38");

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

    public override string CustomVisualPath => "gunslinger_visuals.tscn".ScenePath();
    public override string CustomRestSiteAnimPath => "gunslinger_rest.tscn".ScenePath();
    public override string CustomMerchantAnimPath => "gunslinger_merchant.tscn".ScenePath();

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

    public override string CustomIconTexturePath => "character_icon_gunslinger.png".CharacterUiPath();
    public override string CustomIconOutlineTexturePath => "character_icon_gunslinger_outline.png".CharacterUiPath();
    public override string CustomCharacterSelectIconPath => "char_select_gunslinger.png".CharacterUiPath();
    public override string CustomCharacterSelectLockedIconPath => "char_select_gunslinger_locked.png".CharacterUiPath();
    public override string CustomCharacterSelectBg => "gunslinger_select_bg.tscn".ScenePath();
    public override string CustomEnergyCounterPath => "gunslinger_energy_counter.tscn".ScenePath();
    public override Color EnergyLabelOutlineColor => new("0C2F39");
    public override string CustomMapMarkerPath => "map_marker_gunslinger.png".CharacterUiPath();
}
