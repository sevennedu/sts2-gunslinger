using BaseLib.Config;
using Godot;
using Gunslinger.GunslingerCode.Extensions;
using HarmonyLib;
using MegaCrit.Sts2.addons.mega_text;
using MegaCrit.Sts2.Core.Assets;
using MegaCrit.Sts2.Core.Localization;
using MegaCrit.Sts2.Core.Nodes.Screens.CharacterSelect;

namespace Gunslinger.GunslingerCode.Character;

/// <summary>Button on the character select screen that switches between today's look and the classic one.</summary>
[HarmonyPatch(typeof(NCharacterSelectScreen), nameof(NCharacterSelectScreen.SelectCharacter))]
public static class LookButton
{
    private const string NodeName = "GunslingerLookButton";

    [HarmonyPostfix]
    public static void Show(NCharacterSelectButton charSelectButton, Control ____infoPanel, Control ____bgContainer, MegaLabel ____name)
    {
        var button = ____infoPanel.GetNodeOrNull<Button>(NodeName);
        bool wanted = charSelectButton is { IsRandom: false, IsLocked: false, Character: Gunslinger };
        if (button != null)
        {
            button.Visible = wanted;
            button.SetPressedNoSignal(GunslingerConfig.ClassicLook); // may have changed in the mod settings
        }
        if (!wanted || button != null) return;

        button = new Button
        {
            Name = NodeName,
            ToggleMode = true,
            FocusMode = Control.FocusModeEnum.None, // the controller's confirm button starts the run on this screen
            ButtonPressed = GunslingerConfig.ClassicLook,
            Text = new LocString("settings_ui", "GUNSLINGER-CLASSIC_LOOK.title").GetFormattedText(),
            Icon = ResourceLoader.Load<Texture2D>("classic/character_icon_gunslinger.png".CharacterUiPath()),
            ExpandIcon = true,
            Size = new Vector2(390, 72)
        };
        button.AddThemeFontOverride("font", ____name.GetThemeFont("font"));
        button.AddThemeFontSizeOverride("font_size", 26);
        button.AddThemeStyleboxOverride("normal", Box("8a7a5c", .55f));
        button.AddThemeStyleboxOverride("hover", Box("ffe9a8", .7f));
        button.AddThemeStyleboxOverride("pressed", Box("efc851", .85f));
        button.AddThemeStyleboxOverride("hover_pressed", Box("ffe9a8", .85f));
        ____infoPanel.AddChild(button);
        // beside the panel: the co-op player list covers the area above it, the Ascension picker the one below
        button.Position = new Vector2(____infoPanel.Size.X + 110, ____infoPanel.Size.Y - 150);

        button.Toggled += classic =>
        {
            GunslingerConfig.ClassicLook = classic;
            ModConfig.SaveDebounced<GunslingerConfig>();

            var character = charSelectButton.Character;
            foreach (var old in ____bgContainer.GetChildren())
            {
                ____bgContainer.RemoveChild(old);
                old.QueueFree();
            }
            ____bgContainer.AddChild(PreloadManager.Cache.GetScene(character.CharacterSelectBg).Instantiate<Control>());
            foreach (var part in new[] { "%Icon", "%IconAdd" })
                if (charSelectButton.GetNodeOrNull<TextureRect>(part) is { } icon) icon.Texture = character.CharacterSelectIcon;
        };
    }

    private static StyleBoxFlat Box(string border, float opacity)
    {
        var box = new StyleBoxFlat { BgColor = new Color(.05f, .09f, .12f, opacity), BorderColor = new Color(border) };
        box.SetBorderWidthAll(3);
        box.SetCornerRadiusAll(8);
        box.SetContentMarginAll(8);
        return box;
    }
}
