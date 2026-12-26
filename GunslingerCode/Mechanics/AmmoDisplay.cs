using Gunslinger.GunslingerCode.Extensions;
using Godot;
using HarmonyLib;
using MegaCrit.Sts2.Core.Assets;
using MegaCrit.Sts2.Core.Combat;
using MegaCrit.Sts2.Core.Entities.Players;
using MegaCrit.Sts2.Core.Helpers;
using MegaCrit.Sts2.Core.HoverTips;
using MegaCrit.Sts2.Core.Nodes.Combat;
using MegaCrit.Sts2.Core.Nodes.HoverTips;

namespace Gunslinger.GunslingerCode.Mechanics;

/// <summary>The revolver's cylinder with "5/6" beside it, above the head of every player who uses Ammo.</summary>
[HarmonyPatch(typeof(NCreature), nameof(NCreature._Ready))]
public static class AmmoDisplay
{
    private const float ChamberSize = 19f;
    private const float Rim = 15f;
    private const float MinRing = 21f; // six chambers
    private const float MaxRing = 26f; // the cylinder barely grows, extra chambers shrink instead

    private static void Postfix(NCreature __instance)
    {
        if (__instance.Entity.Player is { } player) Attach(__instance, player);
    }

    private static void Attach(NCreature creature, Player player)
    {
        var row = new HBoxContainer { Name = "GunslingerAmmo", Visible = false, MouseFilter = Control.MouseFilterEnum.Pass };
        row.AddThemeConstantOverride("separation", 6);

        var label = new Label { MouseFilter = Control.MouseFilterEnum.Ignore, VerticalAlignment = VerticalAlignment.Center };
        label.AddThemeFontOverride("font", PreloadManager.Cache.GetAsset<Font>("res://themes/kreon_bold_shared.tres"));
        label.AddThemeFontSizeOverride("font_size", 26);
        label.AddThemeConstantOverride("outline_size", 12);
        label.AddThemeColorOverride("font_outline_color", new Color("2b1810"));

        // The disc stays still under the turning chambers, so its light always comes from above. Both sit in a plain
        // slot because the row would reset the rotation of a direct child.
        var slot = new Control { MouseFilter = Control.MouseFilterEnum.Ignore };
        var disc = Picture("cylinder");
        var wheel = new Control { MouseFilter = Control.MouseFilterEnum.Ignore };
        slot.AddChild(disc);
        slot.AddChild(wheel);
        row.AddChild(slot);
        row.AddChild(label);

        row.MouseEntered += () => NHoverTipSet.CreateAndShow(row, GunslingerTips.Ammo, HoverTipAlignment.Right);
        row.MouseExited += () => NHoverTipSet.Remove(row);
        row.TreeExiting += () => NHoverTipSet.Remove(row);

        int shownAmmo = -1, shownMax = -1;
        var chambers = new List<TextureRect>();
        Tween? spin = null;

        void Refresh()
        {
            int ammo = ChamberManager.GetAmmo(player);
            bool visible = creature.Entity.IsAlive && CombatManager.Instance.IsInProgress
                && ChamberManager.GetResource(player) != null && (player.Character is Character.Gunslinger || ammo > 0);
            if (row.Visible && !visible) NHoverTipSet.Remove(row);
            row.Visible = visible;
            if (!visible) return;

            int max = Math.Max(ammo, ChamberManager.GetMaxAmmo(player));
            if (ammo != shownAmmo || max != shownMax)
            {
                if (max != shownMax) LayOut(slot, disc, wheel, chambers, max);
                for (int i = 0; i < max; i++)
                    chambers[i].Texture = Texture(i >= ammo ? "empty" : ammo == 1 ? "last" : "loaded");
                label.Text = $"{ammo}/{max}";
                label.AddThemeColorOverride("font_color", ammo == 0 ? StsColors.red : StsColors.cream);

                // The next round to fire sits at the top, so each shot turns the cylinder by one chamber.
                float angle = -(ammo - 1) * Mathf.Tau / max;
                spin?.Kill();
                if (shownAmmo < 0)
                {
                    wheel.Rotation = angle;
                }
                else
                {
                    bool reloaded = ammo > shownAmmo;
                    if (reloaded) wheel.Rotation = angle + Mathf.Tau + Mathf.PosMod(wheel.Rotation - angle, Mathf.Tau);
                    spin = wheel.CreateTween();
                    spin.TweenProperty(wheel, "rotation", angle, reloaded ? 0.5f : 0.18f)
                        .SetTrans(Tween.TransitionType.Back).SetEase(Tween.EaseType.Out);
                }
                (shownAmmo, shownMax) = (ammo, max);
            }

            row.Size = Vector2.Zero; // shrinks back to its contents
            // In co-op the game shows what each player is about to play right above the head.
            float gap = player.RunState.Players.Count > 1 ? 84f : 8f;
            row.Position = creature.Hitbox.Position + new Vector2((creature.Hitbox.Size.X - row.Size.X) * 0.5f, -row.Size.Y - gap);
        }

        // Capacity depends on powers and relics that raise no common event, so it is polled.
        var timer = new Godot.Timer { WaitTime = 0.05, Autostart = true };
        timer.Timeout += Refresh;
        row.AddChild(timer);
        creature.AddChild(row);
    }

    private static void LayOut(Control slot, TextureRect disc, Control wheel, List<TextureRect> chambers, int max)
    {
        foreach (var chamber in chambers) chamber.QueueFree();
        chambers.Clear();

        float spread = 2 * Mathf.Sin(Mathf.Pi / Math.Max(max, 2)) * 0.95f; // room per chamber on a ring of radius 1
        float ring = Mathf.Clamp(ChamberSize / spread, MinRing, MaxRing);
        float size = Math.Min(ChamberSize, ring * spread);

        disc.Size = slot.CustomMinimumSize = Vector2.One * 2 * (ring + Rim);
        wheel.Position = disc.Size / 2; // the wheel has no size, so it turns around its own origin
        for (int i = 0; i < max; i++)
        {
            var chamber = Picture("empty");
            chamber.Size = Vector2.One * size;
            chamber.Position = Vector2.Up.Rotated(i * Mathf.Tau / max) * ring - chamber.Size / 2;
            chambers.Add(chamber);
            wheel.AddChild(chamber);
        }
    }

    private static TextureRect Picture(string name) => new()
    {
        Texture = Texture(name),
        ExpandMode = TextureRect.ExpandModeEnum.IgnoreSize,
        MouseFilter = Control.MouseFilterEnum.Ignore
    };

    private static Texture2D Texture(string name) => PreloadManager.Cache.GetTexture2D($"charui/ammo_{name}.png".ImagePath());
}
