"""Builds the Steam gallery (workshop/previews, English and Portuguese) and the page text from the mod's own art and texts.

pagina.py            -> pictures, and the text without them (first upload: Steam gives the addresses only after it)
pagina.py <item id>  -> only the text, with the addresses of the item's gallery
Always writes preview/steam.html, the page as it will look.
"""
import glob
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
from concurrent.futures import ThreadPoolExecutor

from PIL import Image

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
os.chdir(ROOT)
sys.path.insert(0, "tools/art")
import props as P
import svg
from cards import AIM, MUZZLE, READY, YEL, R, burst, desert, face, g, ground, hero, joints, sparks

SHOTS, OUT = "workshop/previews", "preview/pagina"
IMG = "../../Gunslinger/images"
LANGS = {"en": "eng", "pt": "ptb"}
ALL = len(glob.glob("Gunslinger/images/card_portraits/big/*.png")) - 1  # card.png is the fallback picture

HERO = {
    "en": ("The Gunslinger", "A bounty hunter from the ashen badlands who counts every bullet.",
           [("Ammo", "Shots cost Energy and bullets. The cylinder stays loaded between turns."), ("Last Chamber", "Fire the final bullet to hit twice, draw, or gain Energy."), ("Empty Cylinder", "Out of bullets? Reload cards do more.")]),
    "pt": ("O Pistoleiro", "Um caçador de recompensas das terras cinzentas, que conta cada bala.",
           [("Munição", "Tiros custam Energia e balas. O tambor continua carregado entre os turnos."), ("Última Bala", "Dispare a última bala para acertar duas vezes, comprar cartas ou ganhar Energia."), ("Tambor Vazio", "Ficou sem balas? As cartas de recarga rendem mais.")]),
}
BEST = ("fan_the_hammer", "high_noon", "deadeye_mark", "quick_reload", "gunslinger_form")
ROUNDS = {
    "en": ("Five special rounds", "Load them, and your next shots carry the effect. They stack: one bullet can poison, burn and freeze.",
           [("Piercing", "5 more damage and Vulnerable"), ("Incendiary", "4 Powder Burn, which explodes on your Last Chamber"), ("Venom", "4 Poison"), ("Cryo", "1 Weak"), ("Storm", "Lightning deals 4 damage to ALL enemies")]),
    "pt": ("Cinco munições especiais", "Carregue, e seus próximos tiros levam o efeito. Elas se somam: a mesma bala pode envenenar, queimar e congelar.",
           [("Perfurante", "5 de dano a mais e Vulnerável"), ("Incendiária", "4 de Pólvora Viva, que explode na Última Bala"), ("Venenosa", "4 de Veneno"), ("De gelo", "1 de Fraqueza"), ("De raio", "O raio causa 4 de dano a TODOS os inimigos")]),
}
ROUND_ICONS = ("piercing", "incendiary", "venom", "cryo", "storm")
BIG = {
    "en": ("A bigger cylinder, bigger shots", "Grow past six bullets and spend them by the handful."),
    "pt": ("Tambor maior, tiros maiores", "Passe das seis balas e gaste aos punhados."),
}
HEAVY = ("heavy_caliber", "sweeping_fire", "kneecap", "hail_of_bullets", "four_of_a_kind", "wall_of_lead", "hand_cannon", "lead_storm", "ammo_crate", "gatling")
EPOCHS = {
    "en": ("Epochs: play to unlock more", ("Beat Act 1: 3 cards", "Beat Act 2: 3 relics", "Beat Act 3: 3 potions", "Defeat 15 Elites: 3 cards", "Defeat 15 Bosses: 3 relics", "Win on Ascension 1: 3 cards")),
    "pt": ("Épocas: jogue e desbloqueie mais", ("Vença o Ato 1: 3 cartas", "Vença o Ato 2: 3 relíquias", "Vença o Ato 3: 3 poções", "Derrote 15 Elites: 3 cartas", "Derrote 15 Chefes: 3 relíquias", "Vença na Ascensão 1: 3 cartas")),
}

CSS = '''*{box-sizing:border-box;min-width:0}body{margin:0;color:#fdf3e1;font:18px/1.3 "Alegreya Sans",Verdana,sans-serif}
h2,h4,i,s{font-family:"Grenze Gotisch","Alegreya Sans",serif;line-height:1.05;margin:0}h2{font-size:62px;color:#ffc24a}h4{font-size:29px}p{margin:0}ul{list-style:none;margin:0;padding:0}
.shot{width:1280px;height:720px;background:#3a1210;overflow:hidden;position:relative}.half{display:grid;grid-template-columns:560px 1fr}.big{display:block;width:560px;height:720px}
.txt{padding:30px 34px;display:flex;flex-direction:column;justify-content:space-between;gap:16px}.lead{font-size:23px}
.how{display:grid;gap:12px;flex:1}.how li{display:grid;grid-template-columns:76px 1fr;column-gap:18px;align-content:center;align-items:center;background:#6a2218;border-radius:8px;padding:8px 16px}.how img{width:76px;height:76px;object-fit:contain;grid-row:1/3}.how p{font-size:20px;line-height:1.2}.how h4{align-self:end}.how p{align-self:start}
.art{display:grid;grid-template-columns:repeat(5,1fr);gap:10px}.art img,.grid img{display:block;width:100%;border-radius:6px}.art b{display:block;font-size:15px;line-height:1.1;margin-top:5px;text-align:center}
.full{padding:26px 60px;display:flex;flex-direction:column;justify-content:space-between;gap:34px}.full .lead{margin-top:4px}
.grid{display:grid;gap:18px 20px}.grid li{position:relative;background:#6a2218;border-radius:8px;padding-bottom:9px;text-align:center}.grid h4{font-size:23px;margin-top:8px;padding:0 6px}
.grid i,.grid s{position:absolute;top:-8px;height:42px;border-radius:21px;font:700 25px/42px "Grenze Gotisch",serif;text-decoration:none;box-shadow:0 0 0 3px #1b1020;color:#1b1020}
.grid i{left:-8px;width:42px;background:#ffc24a}.grid s{right:-8px;padding:0 12px 0 34px;background:#fdf3e1}.grid s img{position:absolute;left:5px;top:7px;width:28px;height:28px}
.cover{position:absolute;inset:0}.name{position:absolute;right:52px;top:330px;width:560px;text-align:right}.name h2{font-size:100px;line-height:.92;color:#fff3d0;text-shadow:0 5px 0 #2a0c10}.name h2+h2{font-size:64px;color:#ffc24a;margin-top:20px}'''
FONTS = '<link rel=stylesheet href="https://fonts.googleapis.com/css2?family=Alegreya+Sans:wght@400;700&family=Grenze+Gotisch:wght@600;700&display=swap">'


def pictures():
    mz = joints(AIM, MUZZLE)
    flash = lambda x, y, s, z: g(P.flash(R(5)), x + s * mz[0], y + s * mz[1], s=z)
    warm = ("#c84a1a", "#ff9a2e", "#7a2418", "#2a0c14", "#fff0a0")
    jobs = {
        "hero": (560, 720, "140 0 560 720", desert(*warm, 420, 300, 190, seed=17) + ground("#1c0810", 660) + hero(395, 705, 2.0, READY)),
        "rounds": (560, 720, "140 0 560 720", burst("#3a0e1a", "#8e2a1a", "#f0862a", 600, 260, 22, seed=71) + hero(330, 860, 2.3, AIM) + flash(330, 860, 2.3, .95) + sparks(71, 600, 280, 300, 20)),
        "cover": (1280, 720, "0 20 1000 562", desert(*warm, 330, 240, 150, seed=24) + ground("#1c0810", 520) + hero(235, 572, 1.55, AIM) + flash(235, 572, 1.55, .5) + sparks(24, 460, 235, 120, 10)),
        "full": (300, 300, "-110 -110 220 220", P.cylinder(6)), "last": (300, 300, "-110 -110 220 220", P.cylinder(1, last="#ff5a1e")), "empty": (300, 300, "-110 -110 220 220", P.cylinder(0)),
    }
    for name, im in zip(jobs, svg.render(list(jobs.values()))):
        im.save(f"{OUT}/{name}.png")


def panels(lang):
    names = json.load(open(f"Gunslinger/localization/{LANGS[lang]}/cards.json", encoding="utf-8"))
    epochs = json.load(open(f"Gunslinger/localization/{LANGS[lang]}/epochs.json", encoding="utf-8"))
    name = lambda i: names[f"GUNSLINGER-{i.upper()}.title"]
    art = lambda i: f"<img src='{IMG}/card_portraits/big/{i}.png'>"

    def cost(i):
        cs = open(f"GunslingerCode/Cards/{i.title().replace('_', '')}.cs", encoding="utf-8").read()
        energy, ammo = re.search(r"GunslingerCard\((\d).*?(?:ammoCost: (\d))?\)", cs).groups()
        return f"<i>{energy}</i>" + (f"<s><img src='{IMG}/charui/ammo_loaded.png'>{ammo}</s>" if ammo else "")

    title, lead, how = HERO[lang]
    how = "".join(f"<li><img src='{p}.png'><h4>{a}</h4><p>{b}</p></li>" for p, (a, b) in zip(("full", "last", "empty"), how))
    yield f"2_gunslinger_{lang}", f"<section class='shot half'><img class=big src='hero.png'><div class=txt><div><h2>{title}</h2><p class=lead>{lead}</p></div><ul class=how>{how}</ul><ul class=art>{''.join(f'<li>{art(i)}<b>{name(i)}</b></li>' for i in BEST)}</ul></div></section>"
    title, lead, rows = ROUNDS[lang]
    rows = "".join(f"<li><img src='{IMG}/powers/big/{p}_ammo_power.png'><h4>{a}</h4><p>{b}</p></li>" for p, (a, b) in zip(ROUND_ICONS, rows))
    yield f"3_rounds_{lang}", f"<section class='shot half'><img class=big src='rounds.png'><div class=txt><div><h2 style='font-size:54px'>{title}</h2><p class=lead style='margin-top:6px'>{lead}</p></div><ul class=how>{rows}</ul></div></section>"
    title, lead = BIG[lang]
    yield f"4_cards_{lang}", f"<section class='shot full'><div><h2>{title}</h2><p class=lead>{lead}</p></div><ul class=grid style='grid-template-columns:repeat(5,1fr);row-gap:46px;margin-bottom:14px'>{''.join(f'<li>{art(i)}{cost(i)}<h4>{name(i)}</h4></li>' for i in HEAVY)}</ul></section>"
    title, goals = EPOCHS[lang]
    cells = "".join(f"<li><img src='{IMG}/timeline/gunslinger{n}_epoch.png' style='height:214px;object-fit:cover'><h4>{epochs[f'GUNSLINGER{n}_EPOCH.title']}</h4><p>{x}</p></li>" for n, x in enumerate(goals, 2))
    yield f"5_epochs_{lang}", f"<section class='shot full' style='padding:22px 40px'><h2>{title}</h2><ul class=grid style='grid-template-columns:repeat(3,1fr);gap:16px 24px'>{cells}</ul></section>"


def shoot(job):
    name, body = job
    src, png = os.path.abspath(f"{OUT}/{name}.html"), os.path.abspath(f"{OUT}/{name}.png")
    open(src, "w", encoding="utf-8").write(f"<!DOCTYPE html><meta charset=utf-8>{FONTS}<style>{CSS}</style>{body}")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        subprocess.run([svg._browser(), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--allow-file-access-from-files", f"--user-data-dir={tmp}",
                        "--window-size=1280,900", "--virtual-time-budget=9000", f"--screenshot={png}", "file:///" + src.replace("\\", "/")], check=True, capture_output=True, timeout=90)
    Image.open(png).convert("RGB").crop((0, 0, 1280, 720)).save(f"{SHOTS}/{name}.jpg", quality=90)


def text(item):
    """description.txt from the model below, where {name} stands for a gallery picture."""
    model = open("tools/pagina.txt", encoding="utf-8").read().replace("{total}", str(ALL))
    names = sorted(f[:-4] for f in os.listdir(SHOTS) if f.endswith(".jpg"))
    if item:
        page = urllib.request.urlopen(f"https://steamcommunity.com/sharedfiles/filedetails/?id={item}", timeout=30).read().decode()
        urls = list(dict.fromkeys(re.findall(r"https://images\.steamusercontent\.com/ugc/\d+/[0-9A-F]+/", page)))[-len(names):]
        assert len(urls) == len(names), urls  # the gallery keeps the order of the files
        out = re.sub(r"\{(\w+)\}", lambda m: urls[names.index(m[1])], model)
    else:
        out = re.sub(r"\[img\].*?\[/img\]\n", "", model)
    assert len(out) < 8000, len(out)
    open("workshop/description.txt", "w", encoding="utf-8", newline="\n").write(out)

    b = re.sub(r"\{(\w+)\}", rf"../{SHOTS}/\1.jpg", model)
    b = re.sub(r"\[img\](.*?)\[/img\]\n?", r"<img src='\1'>", b).replace("[*]", "<li>").replace("[hr][/hr]", "<hr>")
    b = re.sub(r"\[(/?)(h1|h2|b)\]", r"<\1\2>", re.sub(r"\[url=(.*?)\](.*?)\[/url\]", r"<a href='\1'>\2</a>", b)).replace("[list]\n", "<ul>").replace("[/list]", "</ul>")
    b = re.sub(r"(</h\d>|</ul>|<hr>)\n+", r"\1", b).replace("\n<li>", "<li>").replace("\n</ul>", "</ul>").replace("\n", "<br>")
    title = json.load(open("workshop/workshop.json", encoding="utf-8"))["title"]
    thumbs = "".join(f"<img src='../{SHOTS}/{n}.jpg'>" for n in names)
    open("preview/steam.html", "w", encoding="utf-8").write(f"""<!DOCTYPE html><meta charset=utf-8><title>Steam</title><style>body{{margin:0;background:#1b2838;color:#acb2b8;font:14px/1.5 Arial,sans-serif}}main{{width:940px;margin:auto;padding:24px 0}}a{{color:#5aa9d6}}
.t{{color:#fff;font-size:26px;margin-bottom:14px}}.g{{background:#0004;padding:12px;width:637px}}.g>img{{width:100%;display:block}}.s{{display:flex;gap:6px;margin-top:8px}}.s img{{width:64px;height:48px;object-fit:cover}}
.d{{width:637px;margin-top:20px}}.d img{{max-width:100%;display:block;margin:6px 0 10px}}h1{{font:normal 20px Arial;color:#5aa9d6;margin:14px 0 6px}}h2{{font:normal 18px Arial;color:#5aa9d6;margin:18px 0 4px}}hr{{border:0;border-top:1px solid #4d5a68;margin:24px 0}}ul{{margin:6px 0 10px;padding-left:22px}}b{{color:#d6dadd}}</style>
<main><div class=t>{title}</div><div class=g><img src='../{SHOTS}/{names[0]}.jpg'><div class=s>{thumbs}</div></div><div class=d>{b}</div></main>""")
    print(len(out), "caracteres;", names)


if __name__ == "__main__":
    item = sys.argv[1] if len(sys.argv) > 1 else None
    if not item:
        os.makedirs(OUT, exist_ok=True)
        os.makedirs(SHOTS, exist_ok=True)
        pictures()
        cover = "<section class=shot><img class=cover src='cover.png'><div class=name><h2>The Gunslinger</h2><h2>O Pistoleiro</h2></div></section>"
        with ThreadPoolExecutor(3) as pool:
            list(pool.map(shoot, [("1_cover", cover), *panels("en"), *panels("pt")]))
    text(item)
