"""Plays the combat rig in the real Godot engine and writes preview/animacoes.gif and preview/quadros.png.

With --open it shows a window that loops the animations until it is closed.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.normpath(os.path.join(HERE, ".."))
GODOT = r"C:\megadot\Godot_v4.5.1-stable_mono_win64\Godot_v4.5.1-stable_mono_win64_console.exe"
FPS, W, H = 25, 560, 430
ORDER = [("Idle", 4.0, "Parado"), ("Attack", 1.1, "Ataque"), ("Cast", 1.3, "Recarga"), ("PowerUp", 1.4, "Poder"), ("Hurt", .7, "Dano"), ("Dead", 1.9, "Morte")]

SCRIPT = """extends Node2D
var order := [%s]
const LOOP := %s
var label := Label.new()
var i := -1
var left := 0.0
var player: AnimationPlayer
func _ready():
	RenderingServer.set_default_clear_color(Color("4a5260"))
	var v = load("res://Gunslinger/scenes/gunslinger_visuals.tscn").instantiate()
	v.position = Vector2(250, 390)
	add_child(v)
	label.position = Vector2(14, 8)
	label.visible = LOOP
	add_child(label)
	player = v.get_node("AnimationPlayer")
	assert(player.current_animation == "Idle")
func _process(d):
	left -= d
	if left <= 0.0001:
		i += 1
		if i >= order.size():
			if not LOOP:
				get_tree().quit()
				return
			i = 0
		left = order[i][1]
		player.play(order[i][0])
		label.text = order[i][2]
"""


def main():
    watch = "--open" in sys.argv
    env = dict(os.environ, PATH=os.path.join(os.path.expanduser("~"), ".dotnet") + os.pathsep + os.environ["PATH"])
    tmp = tempfile.mkdtemp(prefix="gunslinger_preview_")
    for d in ("images/character", "scenes"):
        shutil.copytree(os.path.join(MOD, "Gunslinger", d), os.path.join(tmp, "Gunslinger", d), ignore=shutil.ignore_patterns("*.import"))
    open(os.path.join(tmp, "project.godot"), "w").write(f'config_version=5\n[application]\nrun/main_scene="res://m.tscn"\n[display]\nwindow/size/viewport_width={W}\nwindow/size/viewport_height={H}\nwindow/stretch/mode="canvas_items"\n[rendering]\nrenderer/rendering_method="gl_compatibility"\n')
    open(os.path.join(tmp, "m.tscn"), "w").write('[gd_scene load_steps=2 format=3]\n[ext_resource type="Script" path="res://m.gd" id="1"]\n[node name="M" type="Node2D"]\nscript = ExtResource("1")\n')
    open(os.path.join(tmp, "m.gd"), "w").write(SCRIPT % (", ".join(f'["{n}", {t + .6 * watch}, "{label}"]' for n, t, label in ORDER), str(watch).lower()))
    os.mkdir(os.path.join(tmp, "f"))
    if watch:
        subprocess.run([GODOT, "--path", tmp, "--headless", "--import"], capture_output=True, timeout=90, env=env)
        subprocess.run([GODOT, "--path", tmp, "--resolution", f"{W * 2}x{H * 2}"], env=env)
        shutil.rmtree(tmp, ignore_errors=True)
        return 0
    log = ""
    for args in (["--headless", "--import"], ["--fixed-fps", str(FPS), "--write-movie", os.path.join(tmp, "f", "a.png")]):
        r = subprocess.run([GODOT, "--path", tmp, *args], capture_output=True, text=True, timeout=90, encoding="utf-8", errors="replace", env=env)
        log += r.stdout + r.stderr
    errors = [l for l in log.splitlines() if re.search(r"ERROR|couldn't resolve", l)]
    print("\n".join(errors[:15]) or "sem erros do Godot")
    files = sorted(f for f in os.listdir(os.path.join(tmp, "f")) if f.endswith(".png"))
    frames = [Image.open(os.path.join(tmp, "f", f)).convert("RGB") for f in files]
    font, start = ImageFont.truetype("arialbd.ttf", 22), 0
    sheet = Image.new("RGB", (8 * W // 2, len(ORDER) * H // 2))
    for row, (_, t, label) in enumerate(ORDER):
        n = round(t * FPS)
        part = frames[start:start + n]
        for k, fr in enumerate(part):
            ImageDraw.Draw(fr).text((14, 10), label, font=font, fill="#ffd678")
        for c in range(8):
            if part:
                sheet.paste(part[min(len(part) - 1, round(c * (len(part) - 1) / 7))].resize((W // 2, H // 2)), (c * W // 2, row * H // 2))
        start += n
    out = os.path.join(MOD, "preview")
    os.makedirs(out, exist_ok=True)
    frames[0].save(os.path.join(out, "animacoes.gif"), save_all=True, append_images=frames[1:], duration=1000 // FPS, loop=0, optimize=True)
    sheet.save(os.path.join(out, "quadros.png"))
    shutil.rmtree(tmp, ignore_errors=True)
    print(len(frames), "quadros")
    return 1 if errors or len(frames) < 100 else 0


if __name__ == "__main__":
    sys.exit(main())
