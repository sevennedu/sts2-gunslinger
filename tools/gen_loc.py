import json, os

base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Gunslinger", "localization")

def save_loc(lang, table, data):
    folder = os.path.join(base, lang)
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, f"{table}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# ======================== ENGLISH (eng) ========================
save_loc("eng", "characters", {
    "GUNSLINGER-GUNSLINGER.title": "The Gunslinger",
    "GUNSLINGER-GUNSLINGER.titleObject": "The Gunslinger",
    "GUNSLINGER-GUNSLINGER.shortTitle": "Gunslinger",
    "GUNSLINGER-GUNSLINGER.description": "A relentless bounty hunter from the ashen badlands.\nCounts every shot in his six-chamber revolver to unleash devastating Last Chamber finishers and Quick Reloads.",
    "GUNSLINGER-GUNSLINGER.pronounObject": "him",
    "GUNSLINGER-GUNSLINGER.possessiveAdjective": "his",
    "GUNSLINGER-GUNSLINGER.pronounPossessive": "his",
    "GUNSLINGER-GUNSLINGER.pronounSubject": "he",
    "GUNSLINGER-GUNSLINGER.goldMonologue": "[sine]Every coin buys more lead and powder...[/sine]",
    "GUNSLINGER-GUNSLINGER.eventDeathPrevention": "Not my time yet. Still got a round in the chamber.",
    "GUNSLINGER-GUNSLINGER.aromaPrinciple": "[sine][gold]Six chambers. Six graves. Make the last shot count.[/gold][/sine]",
    "GUNSLINGER-GUNSLINGER.cardsModifierTitle": "Gunslinger Cards",
    "GUNSLINGER-GUNSLINGER.cardsModifierDescription": "Gunslinger cards will now appear in rewards and shops.",
    "GUNSLINGER-GUNSLINGER.banter.alive.endTurnPing": "Draw fast, partner.",
    "GUNSLINGER-GUNSLINGER.banter.dead.endTurnPing": "...",
    "GUNSLINGER-GUNSLINGER.bestiaryQuote": "Another bounty for the board."
})

save_loc("eng", "ancients", {
    "THE_ARCHITECT.talk.GUNSLINGER-GUNSLINGER.0-0r.char": "You're at the top of my bounty list, Architect.",
    "THE_ARCHITECT.talk.GUNSLINGER-GUNSLINGER.0-0r.next": "Cock Revolver",
    "THE_ARCHITECT.talk.GUNSLINGER-GUNSLINGER.0-1r.ancient": "Lead and gunpowder against eternity? Amusing.",
    "THE_ARCHITECT.talk.GUNSLINGER-GUNSLINGER.0-attack": "Open Fire"
})

save_loc("eng", "static_hover_tips", {
    "GUNSLINGER-AMMO.title": "Ammo (Cylinder)",
    "GUNSLINGER-AMMO.description": "Bullets loaded in your revolver (default max [blue]6[/blue]). Shot attacks spend [gold]Ammo[/gold] shown next to their Energy cost. Your cylinder persists between turns.",
    "GUNSLINGER-LAST_CHAMBER.title": "Last Chamber",
    "GUNSLINGER-LAST_CHAMBER.description": "Triggers when a card spends the final bullet in your cylinder, bringing your [gold]Ammo[/gold] to [blue]0[/blue].",
    "GUNSLINGER-EMPTY_CYLINDER.title": "Empty Cylinder",
    "GUNSLINGER-EMPTY_CYLINDER.description": "Triggers as a Quick Reload bonus when played while you have [blue]0[/blue] [gold]Ammo[/gold]."
})

save_loc("eng", "card_keywords", {})

save_loc("eng", "powers", {
    "GUNSLINGER-PIERCING_AMMO_POWER.title": "Piercing Rounds",
    "GUNSLINGER-PIERCING_AMMO_POWER.description": "Your next Attacks that spend [gold]Ammo[/gold] deal [blue]5[/blue] additional damage and apply [blue]1[/blue] [gold]Vulnerable[/gold].",
    "GUNSLINGER-PIERCING_AMMO_POWER.smartDescription": "Your next [blue]{Amount}[/blue] {Amount:plural:Attack|Attacks} that spend [gold]Ammo[/gold] deal [blue]5[/blue] additional damage and apply [blue]1[/blue] [gold]Vulnerable[/gold].",

    "GUNSLINGER-INCENDIARY_AMMO_POWER.title": "Incendiary Rounds",
    "GUNSLINGER-INCENDIARY_AMMO_POWER.description": "Your next Attacks that spend [gold]Ammo[/gold] apply [blue]4[/blue] [gold]Powder Burn[/gold].",
    "GUNSLINGER-INCENDIARY_AMMO_POWER.smartDescription": "Your next [blue]{Amount}[/blue] {Amount:plural:Attack|Attacks} that spend [gold]Ammo[/gold] apply [blue]4[/blue] [gold]Powder Burn[/gold].",

    "GUNSLINGER-POWDER_BURN_POWER.title": "Powder Burn",
    "GUNSLINGER-POWDER_BURN_POWER.description": "At the end of its turn, takes damage equal to stacks and halves. Detonates immediately for [blue]2x[/blue] damage if hit by a [gold]Last Chamber[/gold] shot.",
    "GUNSLINGER-POWDER_BURN_POWER.smartDescription": "At the end of its turn, takes [blue]{Amount}[/blue] damage and halves. Hit by [gold]Last Chamber[/gold]: detonates immediately for double damage!",

    "GUNSLINGER-BOUNTY_MARK_POWER.title": "Bounty Mark",
    "GUNSLINGER-BOUNTY_MARK_POWER.description": "Takes additional damage from Attacks. When slain, the killer gains [blue]6[/blue] [gold]Block[/gold] and reloads [blue]1[/blue] [gold]Ammo[/gold].",
    "GUNSLINGER-BOUNTY_MARK_POWER.smartDescription": "Takes [blue]{Amount}[/blue] extra damage from Attacks. When slain, grants [blue]6[/blue] [gold]Block[/gold] and reloads [blue]1[/blue] [gold]Ammo[/gold].",

    "GUNSLINGER-BANDOLIER_POWER.title": "Twin Bandolier",
    "GUNSLINGER-BANDOLIER_POWER.description": "Increases maximum [gold]Ammo[/gold] capacity and reloads [blue]1[/blue] [gold]Ammo[/gold] at the start of each turn.",
    "GUNSLINGER-BANDOLIER_POWER.smartDescription": "Max [gold]Ammo[/gold] capacity increased by [blue]{Amount}[/blue]. At the start of your turn, reload [blue]1[/blue] [gold]Ammo[/gold].",

    "GUNSLINGER-IRON_GRIT_POWER.title": "True Grit",
    "GUNSLINGER-IRON_GRIT_POWER.description": "Whenever you reload [gold]Ammo[/gold] or fire your [gold]Last Chamber[/gold], gain [gold]Block[/gold].",
    "GUNSLINGER-IRON_GRIT_POWER.smartDescription": "Whenever you reload [gold]Ammo[/gold] or fire your [gold]Last Chamber[/gold], gain [blue]{Amount}[/blue] [gold]Block[/gold].",

    "GUNSLINGER-GUNSLINGER_FORM_POWER.title": "Legend of the West",
    "GUNSLINGER-GUNSLINGER_FORM_POWER.description": "At the start of your turn, reload [gold]Ammo[/gold], add a [gold]Hair Trigger[/gold] to your Hand, and load [gold]Piercing[/gold] and [gold]Incendiary[/gold] rounds.",
    "GUNSLINGER-GUNSLINGER_FORM_POWER.smartDescription": "At the start of your turn, reload [blue]2[/blue]x[blue]{Amount}[/blue] [gold]Ammo[/gold], add [blue]{Amount}[/blue] [gold]Hair Trigger[/gold] into your [gold]Hand[/gold], and gain [blue]{Amount}[/blue] [gold]Piercing[/gold] and [gold]Incendiary Rounds[/gold]."
})

save_loc("eng", "relics", {
    "GUNSLINGER-BRASS_PEACEMAKER.title": "Brass Peacemaker",
    "GUNSLINGER-BRASS_PEACEMAKER.description": "Start each combat with a full cylinder of [gold]Ammo[/gold]. The first time each turn you fire your [gold]Last Chamber[/gold], gain [blue]1[/blue] Energy and draw [blue]1[/blue] card.",
    "GUNSLINGER-BRASS_PEACEMAKER.flavor": "Six notches carved along the barrel—and room for plenty more.",

    "GUNSLINGER-LUCKY_SPUR.title": "Lucky Spur",
    "GUNSLINGER-LUCKY_SPUR.description": "At the start of your turn, if you have [blue]2[/blue] or less [gold]Ammo[/gold], reload [blue]2[/blue] [gold]Ammo[/gold] and gain [blue]{Block}[/blue] [gold]Block[/gold].",
    "GUNSLINGER-LUCKY_SPUR.flavor": "Jingles just loud enough to warn fools out of the street.",

    "GUNSLINGER-OBSIDIAN_CYLINDER.title": "Obsidian Cylinder",
    "GUNSLINGER-OBSIDIAN_CYLINDER.description": "Increases maximum [gold]Ammo[/gold] capacity by [blue]2[/blue]. Start each combat with [blue]2[/blue] [gold]Piercing Rounds[/gold].",
    "GUNSLINGER-OBSIDIAN_CYLINDER.flavor": "Forged from Spire volcanic glass; never warps, no matter how hot the barrel gets."
})

save_loc("eng", "potions", {
    "GUNSLINGER-GUNPOWDER_TONIC.title": "Gunpowder Tonic",
    "GUNSLINGER-GUNPOWDER_TONIC.description": "Fully reload your [gold]Ammo[/gold] and gain [blue]3[/blue] [gold]Piercing Rounds[/gold] and [blue]3[/blue] [gold]Incendiary Rounds[/gold]."
})

save_loc("eng", "cards", {
    "GUNSLINGER-GUN_STRIKE.title": "Gunshot",
    "GUNSLINGER-GUN_STRIKE.description": "Deal {Damage:diff()} damage.",

    "GUNSLINGER-TAKE_COVER.title": "Take Cover",
    "GUNSLINGER-TAKE_COVER.description": "Gain {Block:diff()} [gold]Block[/gold].",

    "GUNSLINGER-FAN_SHOT.title": "Snap Shot",
    "GUNSLINGER-FAN_SHOT.description": "Deal {Damage:diff()} damage.\n[gold]Last Chamber[/gold]: Hits twice and applies {VulnerablePower:diff()} [gold]Vulnerable[/gold].",

    "GUNSLINGER-QUICK_RELOAD.title": "Quick Reload",
    "GUNSLINGER-QUICK_RELOAD.description": "Reload {AmmoGain:diff()} [gold]Ammo[/gold].\n[gold]Empty Cylinder[/gold]: Reload [blue]2[/blue] more and draw {Cards:diff()} card.",

    "GUNSLINGER-HAIR_TRIGGER.title": "Hair Trigger",
    "GUNSLINGER-HAIR_TRIGGER.description": "Deal {Damage:diff()} damage.\n[gold]Last Chamber[/gold]: Draw {Cards:diff()} card.",

    "GUNSLINGER-DOUBLE_TAP.title": "Double Tap",
    "GUNSLINGER-DOUBLE_TAP.description": "Deal {Damage:diff()} damage {HitCount:diff()} times.",

    "GUNSLINGER-WARNING_SHOT.title": "Warning Shot",
    "GUNSLINGER-WARNING_SHOT.description": "Deal {Damage:diff()} damage.\nApply {WeakPower:diff()} [gold]Weak[/gold] and gain {Block:diff()} [gold]Block[/gold].",

    "GUNSLINGER-SPIN_CYLINDER.title": "Spin Cylinder",
    "GUNSLINGER-SPIN_CYLINDER.description": "Reload {AmmoGain:diff()} [gold]Ammo[/gold].\nGain {Block:diff()} [gold]Block[/gold].",

    "GUNSLINGER-COMBAT_ROLL.title": "Tactical Roll",
    "GUNSLINGER-COMBAT_ROLL.description": "Gain {Block:diff()} [gold]Block[/gold].\nReload {AmmoGain:diff()} [gold]Ammo[/gold].",

    "GUNSLINGER-RICOCHET_SHOT.title": "Ricochet Shot",
    "GUNSLINGER-RICOCHET_SHOT.description": "Deal {Damage:diff()} damage to random enemies {HitCount:diff()} times.",

    "GUNSLINGER-DEADEYE_MARK.title": "Deadeye Mark",
    "GUNSLINGER-DEADEYE_MARK.description": "Apply {BountyMarkPower:diff()} [gold]Bounty Mark[/gold] and {VulnerablePower:diff()} [gold]Vulnerable[/gold].\nDraw {Cards:diff()} card.",

    "GUNSLINGER-BUCKSHOT.title": "Buckshot",
    "GUNSLINGER-BUCKSHOT.description": "Deal {Damage:diff()} damage to ALL enemies.",

    "GUNSLINGER-SPEEDLOADER.title": "Speedloader",
    "GUNSLINGER-SPEEDLOADER.description": "Fully reload your [gold]Ammo[/gold].\n[gold]Empty Cylinder[/gold]: Gain [blue]1[/blue] Energy and draw {Cards:diff()} {Cards:plural:card|cards}.",

    "GUNSLINGER-PISTOL_WHIP.title": "Pistol Whip",
    "GUNSLINGER-PISTOL_WHIP.description": "Costs [blue]0[/blue] [gold]Ammo[/gold].\nDeal {Damage:diff()} damage and reload {AmmoGain:diff()} [gold]Ammo[/gold].",

    "GUNSLINGER-SILVER_BULLETS.title": "Silver Bullets",
    "GUNSLINGER-SILVER_BULLETS.description": "Reload {AmmoGain:diff()} [gold]Ammo[/gold].\nLoad {PiercingAmmoPower:diff()} [gold]Piercing Rounds[/gold].",

    "GUNSLINGER-DRAGONS_BREATH.title": "Dragon's Breath",
    "GUNSLINGER-DRAGONS_BREATH.description": "Reload {AmmoGain:diff()} [gold]Ammo[/gold].\nLoad {IncendiaryAmmoPower:diff()} [gold]Incendiary Rounds[/gold].",

    "GUNSLINGER-SHOWDOWN.title": "Showdown",
    "GUNSLINGER-SHOWDOWN.description": "Deal {Damage:diff()} damage. Hits twice if the target has [gold]Bounty Mark[/gold].\n[gold]Last Chamber[/gold]: Gain [blue]1[/blue] Energy.",

    "GUNSLINGER-SMOKE_BOMB.title": "Gunpowder Smoke",
    "GUNSLINGER-SMOKE_BOMB.description": "Gain {Block:diff()} [gold]Block[/gold] and apply {WeakPower:diff()} [gold]Weak[/gold] to ALL enemies.\n[gold]Empty Cylinder[/gold]: Reload {AmmoGain:diff()} [gold]Ammo[/gold].",

    "GUNSLINGER-QUICK_DRAW.title": "Lightning Draw",
    "GUNSLINGER-QUICK_DRAW.description": "Draw {Cards:diff()} cards.\nAdd {Triggers:diff()} [gold]Hair Trigger[/gold] into your [gold]Hand[/gold].",

    "GUNSLINGER-BANDOLIER_CARD.title": "Twin Bandolier",
    "GUNSLINGER-BANDOLIER_CARD.description": "Increase max [gold]Ammo[/gold] by {BandolierPower:diff()} and reload {BandolierPower:diff()} [gold]Ammo[/gold].\nStart of turn: reload [blue]1[/blue] [gold]Ammo[/gold].",

    "GUNSLINGER-IRON_GRIT_CARD.title": "True Grit",
    "GUNSLINGER-IRON_GRIT_CARD.description": "Whenever you reload [gold]Ammo[/gold] or fire your [gold]Last Chamber[/gold], gain {IronGritPower:diff()} [gold]Block[/gold].",

    "GUNSLINGER-TRICK_SHOT.title": "Trick Shot",
    "GUNSLINGER-TRICK_SHOT.description": "Deal {Damage:diff()} damage and draw {Cards:diff()} card.\nHits twice if you reloaded this turn.",

    "GUNSLINGER-FAN_THE_HAMMER.title": "Fan the Hammer",
    "GUNSLINGER-FAN_THE_HAMMER.description": "Spend ALL remaining [gold]Ammo[/gold] (X).\nDeal {Damage:diff()} damage to random enemies X times.",

    "GUNSLINGER-HIGH_NOON.title": "High Noon",
    "GUNSLINGER-HIGH_NOON.description": "Deal {Damage:diff()} damage to ALL enemies.\n[gold]Last Chamber[/gold]: Deal +{BonusDamage:diff()} damage and apply {VulnerablePower:diff()} [gold]Vulnerable[/gold].",

    "GUNSLINGER-RUSSIAN_ROULETTE.title": "Russian Roulette",
    "GUNSLINGER-RUSSIAN_ROULETTE.description": "Empty your cylinder to gain [blue]2[/blue] Energy and draw {Cards:diff()} cards.\n[gold]Empty Cylinder[/gold]: Full reload, +[blue]1[/blue] Energy, and {PiercingAmmoPower:diff()} [gold]Piercing Rounds[/gold].",

    "GUNSLINGER-GUNSLINGER_FORM.title": "Legend of the West",
    "GUNSLINGER-GUNSLINGER_FORM.description": "Start of turn: reload [blue]2[/blue] [gold]Ammo[/gold], add a [gold]Hair Trigger[/gold] to your [gold]Hand[/gold], and load [blue]1[/blue] [gold]Piercing[/gold] & [blue]1[/blue] [gold]Incendiary Round[/gold]."
})

# ======================== PORTUGUESE-BR (ptb) ========================
save_loc("ptb", "characters", {
    "GUNSLINGER-GUNSLINGER.title": "O Pistoleiro",
    "GUNSLINGER-GUNSLINGER.titleObject": "O Pistoleiro",
    "GUNSLINGER-GUNSLINGER.shortTitle": "Pistoleiro",
    "GUNSLINGER-GUNSLINGER.description": "Um caçador de recompensas implacável das terras cinzentas.\nConta cada bala do seu revólver de seis câmaras para encaixar tiros fatais de Última Bala e Recargas Rápidas.",
    "GUNSLINGER-GUNSLINGER.pronounObject": "ele",
    "GUNSLINGER-GUNSLINGER.possessiveAdjective": "seu",
    "GUNSLINGER-GUNSLINGER.pronounPossessive": "dele",
    "GUNSLINGER-GUNSLINGER.pronounSubject": "ele",
    "GUNSLINGER-GUNSLINGER.goldMonologue": "[sine]Cada moeda compra mais chumbo e pólvora...[/sine]",
    "GUNSLINGER-GUNSLINGER.eventDeathPrevention": "Ainda não chegou minha hora. Resta uma bala na agulha.",
    "GUNSLINGER-GUNSLINGER.aromaPrinciple": "[sine][gold]Seis câmaras. Seis covas. A última bala nunca erra.[/gold][/sine]",
    "GUNSLINGER-GUNSLINGER.cardsModifierTitle": "Cartas do Pistoleiro",
    "GUNSLINGER-GUNSLINGER.cardsModifierDescription": "Cartas do Pistoleiro agora aparecerão em recompensas e lojas.",
    "GUNSLINGER-GUNSLINGER.banter.alive.endTurnPing": "Saca logo, parceiro.",
    "GUNSLINGER-GUNSLINGER.banter.dead.endTurnPing": "...",
    "GUNSLINGER-GUNSLINGER.bestiaryQuote": "Mais um cartaz de procurado riscado."
})

save_loc("ptb", "ancients", {
    "THE_ARCHITECT.talk.GUNSLINGER-GUNSLINGER.0-0r.char": "Seu nome está no topo da minha lista de recompensas, Arquiteto.",
    "THE_ARCHITECT.talk.GUNSLINGER-GUNSLINGER.0-0r.next": "Engatilhar Revólver",
    "THE_ARCHITECT.talk.GUNSLINGER-GUNSLINGER.0-1r.ancient": "Chumbo e pólvora contra a eternidade? Curioso.",
    "THE_ARCHITECT.talk.GUNSLINGER-GUNSLINGER.0-attack": "Abrir Fogo"
})

save_loc("ptb", "static_hover_tips", {
    "GUNSLINGER-AMMO.title": "Munição (Tambor)",
    "GUNSLINGER-AMMO.description": "Balas carregadas no seu revólver (máximo padrão [blue]6[/blue]). Ataques de disparo gastam [gold]Munição[/gold] exibida ao lado do custo de Energia. O tambor é mantido entre turnos.",
    "GUNSLINGER-LAST_CHAMBER.title": "Última Bala",
    "GUNSLINGER-LAST_CHAMBER.description": "Ativa quando uma carta consome a última bala do tambor, levando sua [gold]Munição[/gold] exatamente a [blue]0[/blue].",
    "GUNSLINGER-EMPTY_CYLINDER.title": "Tambor Vazio",
    "GUNSLINGER-EMPTY_CYLINDER.description": "Bônus de Recarga Rápida ativado ao jogar a carta enquanto você tiver [blue]0[/blue] de [gold]Munição[/gold]."
})

save_loc("ptb", "card_keywords", {})

save_loc("ptb", "powers", {
    "GUNSLINGER-PIERCING_AMMO_POWER.title": "Bala Perfurante",
    "GUNSLINGER-PIERCING_AMMO_POWER.description": "Seus próximos Ataques que gastam [gold]Munição[/gold] causam +[blue]5[/blue] de dano e aplicam [blue]1[/blue] de [gold]Vulnerável[/gold].",
    "GUNSLINGER-PIERCING_AMMO_POWER.smartDescription": "Seus próximos [blue]{Amount}[/blue] {Amount:plural:Ataque|Ataques} com [gold]Munição[/gold] causam +[blue]5[/blue] de dano e aplicam [blue]1[/blue] de [gold]Vulnerável[/gold].",

    "GUNSLINGER-INCENDIARY_AMMO_POWER.title": "Bala Incendiária",
    "GUNSLINGER-INCENDIARY_AMMO_POWER.description": "Seus próximos Ataques que gastam [gold]Munição[/gold] aplicam [blue]4[/blue] de [gold]Pólvora Viva[/gold].",
    "GUNSLINGER-INCENDIARY_AMMO_POWER.smartDescription": "Seus próximos [blue]{Amount}[/blue] {Amount:plural:Ataque|Ataques} com [gold]Munição[/gold] aplicam [blue]4[/blue] de [gold]Pólvora Viva[/gold].",

    "GUNSLINGER-POWDER_BURN_POWER.title": "Pólvora Viva",
    "GUNSLINGER-POWDER_BURN_POWER.description": "No fim do turno do inimigo, causa dano igual aos acúmulos e cai pela metade. Se atingido por uma [gold]Última Bala[/gold], detona imediatamente causando o dobro de dano!",
    "GUNSLINGER-POWDER_BURN_POWER.smartDescription": "No fim do turno, sofre [blue]{Amount}[/blue] de dano e cai pela metade. Atingido por [gold]Última Bala[/gold]: detona causando o dobro de dano!",

    "GUNSLINGER-BOUNTY_MARK_POWER.title": "Marca de Caça",
    "GUNSLINGER-BOUNTY_MARK_POWER.description": "Sofre dano adicional de Ataques. Ao ser abatido, concede [blue]6[/blue] de [gold]Proteção[/gold] e recarrega [blue]1[/blue] de [gold]Munição[/gold].",
    "GUNSLINGER-BOUNTY_MARK_POWER.smartDescription": "Sofre +[blue]{Amount}[/blue] de dano de Ataques. Ao ser abatido, concede [blue]6[/blue] de [gold]Proteção[/gold] e recarrega [blue]1[/blue] de [gold]Munição[/gold].",

    "GUNSLINGER-BANDOLIER_POWER.title": "Bandoleira Dupla",
    "GUNSLINGER-BANDOLIER_POWER.description": "Aumenta a capacidade máxima de [gold]Munição[/gold] e recarrega [blue]1[/blue] de [gold]Munição[/gold] no início de cada turno.",
    "GUNSLINGER-BANDOLIER_POWER.smartDescription": "Capacidade máxima de [gold]Munição[/gold] +[blue]{Amount}[/blue]. No início do seu turno, recarrega [blue]1[/blue] de [gold]Munição[/gold].",

    "GUNSLINGER-IRON_GRIT_POWER.title": "Sangue-Frio",
    "GUNSLINGER-IRON_GRIT_POWER.description": "Sempre que você recarregar [gold]Munição[/gold] ou disparar sua [gold]Última Bala[/gold], receba [gold]Proteção[/gold].",
    "GUNSLINGER-IRON_GRIT_POWER.smartDescription": "Sempre que recarregar [gold]Munição[/gold] ou disparar sua [gold]Última Bala[/gold], receba [blue]{Amount}[/blue] de [gold]Proteção[/gold].",

    "GUNSLINGER-GUNSLINGER_FORM_POWER.title": "Lenda do Oeste",
    "GUNSLINGER-GUNSLINGER_FORM_POWER.description": "No início do seu turno, recarrega [gold]Munição[/gold], adiciona [gold]Gatilho Leve[/gold] na Mão e carrega [gold]Bala Perfurante[/gold] e [gold]Incendiária[/gold].",
    "GUNSLINGER-GUNSLINGER_FORM_POWER.smartDescription": "No início do turno, recarregue [blue]2[/blue]x[blue]{Amount}[/blue] de [gold]Munição[/gold], adicione [blue]{Amount}[/blue] [gold]Gatilho Leve[/gold] na [gold]Mão[/gold] e receba [blue]{Amount}[/blue] [gold]Bala Perfurante[/gold] e [gold]Incendiária[/gold]."
})

save_loc("ptb", "relics", {
    "GUNSLINGER-BRASS_PEACEMAKER.title": "Pacificador de Latão",
    "GUNSLINGER-BRASS_PEACEMAKER.description": "Inicie cada combate com o Tambor cheio de [gold]Munição[/gold]. Na primeira vez a cada turno que você disparar sua [gold]Última Bala[/gold], receba [blue]1[/blue] de Energia e compre [blue]1[/blue] carta.",
    "GUNSLINGER-BRASS_PEACEMAKER.flavor": "Seis marcas entalhadas no cano — e espaço de sobra para muitas mais.",

    "GUNSLINGER-LUCKY_SPUR.title": "Espora da Sorte",
    "GUNSLINGER-LUCKY_SPUR.description": "No início do seu turno, se tiver [blue]2[/blue] ou menos de [gold]Munição[/gold], recarregue [blue]2[/blue] de [gold]Munição[/gold] e receba [blue]{Block}[/blue] de [gold]Proteção[/gold].",
    "GUNSLINGER-LUCKY_SPUR.flavor": "Tilinta alto o bastante para avisar os tolos a saírem do caminho.",

    "GUNSLINGER-OBSIDIAN_CYLINDER.title": "Tambor de Obsidiana",
    "GUNSLINGER-OBSIDIAN_CYLINDER.description": "Aumenta a capacidade máxima de [gold]Munição[/gold] em [blue]2[/blue]. Inicie cada combate com [blue]2[/blue] [gold]Balas Perfurantes[/gold].",
    "GUNSLINGER-OBSIDIAN_CYLINDER.flavor": "Forjado em vidro vulcânico do Pináculo; nunca empena, não importa o calor do tiroteio."
})

save_loc("ptb", "potions", {
    "GUNSLINGER-GUNPOWDER_TONIC.title": "Tônico de Pólvora",
    "GUNSLINGER-GUNPOWDER_TONIC.description": "Recarregue toda a sua [gold]Munição[/gold] e receba [blue]3[/blue] [gold]Balas Perfurantes[/gold] e [blue]3[/blue] [gold]Balas Incendiárias[/gold]."
})

save_loc("ptb", "cards", {
    "GUNSLINGER-GUN_STRIKE.title": "Disparo",
    "GUNSLINGER-GUN_STRIKE.description": "Cause {Damage:diff()} de dano.",

    "GUNSLINGER-TAKE_COVER.title": "Cobertura",
    "GUNSLINGER-TAKE_COVER.description": "Receba {Block:diff()} de [gold]Proteção[/gold].",

    "GUNSLINGER-FAN_SHOT.title": "Tiro Rápido",
    "GUNSLINGER-FAN_SHOT.description": "Cause {Damage:diff()} de dano.\n[gold]Última Bala[/gold]: Acerta 2 vezes e aplica {VulnerablePower:diff()} de [gold]Vulnerável[/gold].",

    "GUNSLINGER-QUICK_RELOAD.title": "Recarga Rápida",
    "GUNSLINGER-QUICK_RELOAD.description": "Recarregue {AmmoGain:diff()} de [gold]Munição[/gold].\n[gold]Tambor Vazio[/gold]: Recarregue +[blue]2[/blue] e compre {Cards:diff()} carta.",

    "GUNSLINGER-HAIR_TRIGGER.title": "Gatilho Leve",
    "GUNSLINGER-HAIR_TRIGGER.description": "Cause {Damage:diff()} de dano.\n[gold]Última Bala[/gold]: Compre {Cards:diff()} carta.",

    "GUNSLINGER-DOUBLE_TAP.title": "Tiro Duplo",
    "GUNSLINGER-DOUBLE_TAP.description": "Cause {Damage:diff()} de dano {HitCount:diff()} vezes.",

    "GUNSLINGER-WARNING_SHOT.title": "Tiro de Aviso",
    "GUNSLINGER-WARNING_SHOT.description": "Cause {Damage:diff()} de dano.\nAplique {WeakPower:diff()} de [gold]Fraqueza[/gold] e receba {Block:diff()} de [gold]Proteção[/gold].",

    "GUNSLINGER-SPIN_CYLINDER.title": "Girar o Tambor",
    "GUNSLINGER-SPIN_CYLINDER.description": "Recarregue {AmmoGain:diff()} de [gold]Munição[/gold].\nReceba {Block:diff()} de [gold]Proteção[/gold].",

    "GUNSLINGER-COMBAT_ROLL.title": "Rolamento Tático",
    "GUNSLINGER-COMBAT_ROLL.description": "Receba {Block:diff()} de [gold]Proteção[/gold].\nRecarregue {AmmoGain:diff()} de [gold]Munição[/gold].",

    "GUNSLINGER-RICOCHET_SHOT.title": "Tiro Ricochete",
    "GUNSLINGER-RICOCHET_SHOT.description": "Cause {Damage:diff()} de dano a inimigos aleatórios {HitCount:diff()} vezes.",

    "GUNSLINGER-DEADEYE_MARK.title": "Mirar na Testa",
    "GUNSLINGER-DEADEYE_MARK.description": "Aplique {BountyMarkPower:diff()} de [gold]Marca de Caça[/gold] e {VulnerablePower:diff()} de [gold]Vulnerável[/gold].\nCompre {Cards:diff()} carta.",

    "GUNSLINGER-BUCKSHOT.title": "Cartucho de Chumbo",
    "GUNSLINGER-BUCKSHOT.description": "Cause {Damage:diff()} de dano a TODOS os inimigos.",

    "GUNSLINGER-SPEEDLOADER.title": "Municiador Rápido",
    "GUNSLINGER-SPEEDLOADER.description": "Recarregue toda a sua [gold]Munição[/gold].\n[gold]Tambor Vazio[/gold]: Receba [blue]1[/blue] de Energia e compre {Cards:diff()} {Cards:plural:carta|cartas}.",

    "GUNSLINGER-PISTOL_WHIP.title": "Coronhada",
    "GUNSLINGER-PISTOL_WHIP.description": "Custa [blue]0[/blue] de [gold]Munição[/gold].\nCause {Damage:diff()} de dano e recarregue {AmmoGain:diff()} de [gold]Munição[/gold].",

    "GUNSLINGER-SILVER_BULLETS.title": "Balas de Prata",
    "GUNSLINGER-SILVER_BULLETS.description": "Recarregue {AmmoGain:diff()} de [gold]Munição[/gold].\nCarregue {PiercingAmmoPower:diff()} [gold]Balas Perfurantes[/gold].",

    "GUNSLINGER-DRAGONS_BREATH.title": "Sopro do Dragão",
    "GUNSLINGER-DRAGONS_BREATH.description": "Recarregue {AmmoGain:diff()} de [gold]Munição[/gold].\nCarregue {IncendiaryAmmoPower:diff()} [gold]Balas Incendiárias[/gold].",

    "GUNSLINGER-SHOWDOWN.title": "Duelo ao Meio-Dia",
    "GUNSLINGER-SHOWDOWN.description": "Cause {Damage:diff()} de dano. Acerta 2 vezes se o alvo tiver [gold]Marca de Caça[/gold].\n[gold]Última Bala[/gold]: Receba [blue]1[/blue] de Energia.",

    "GUNSLINGER-SMOKE_BOMB.title": "Cortina de Pólvora",
    "GUNSLINGER-SMOKE_BOMB.description": "Receba {Block:diff()} de [gold]Proteção[/gold] e aplique {WeakPower:diff()} de [gold]Fraqueza[/gold] a TODOS os inimigos.\n[gold]Tambor Vazio[/gold]: Recarregue {AmmoGain:diff()} de [gold]Munição[/gold].",

    "GUNSLINGER-QUICK_DRAW.title": "Saque Relâmpago",
    "GUNSLINGER-QUICK_DRAW.description": "Compre {Cards:diff()} cartas.\nAdicione {Triggers:diff()} [gold]Gatilho Leve[/gold] na sua [gold]Mão[/gold].",

    "GUNSLINGER-BANDOLIER_CARD.title": "Bandoleira Dupla",
    "GUNSLINGER-BANDOLIER_CARD.description": "Aumente a [gold]Munição[/gold] máx. em {BandolierPower:diff()} e recarregue {BandolierPower:diff()}.\nInício do turno: recarregue [blue]1[/blue] de [gold]Munição[/gold].",

    "GUNSLINGER-IRON_GRIT_CARD.title": "Sangue-Frio",
    "GUNSLINGER-IRON_GRIT_CARD.description": "Sempre que recarregar [gold]Munição[/gold] ou disparar sua [gold]Última Bala[/gold], receba {IronGritPower:diff()} de [gold]Proteção[/gold].",

    "GUNSLINGER-TRICK_SHOT.title": "Tiro Acrobático",
    "GUNSLINGER-TRICK_SHOT.description": "Cause {Damage:diff()} de dano e compre {Cards:diff()} carta.\nAcerta 2 vezes se você já recarregou neste turno.",

    "GUNSLINGER-FAN_THE_HAMMER.title": "Descarregar o Tambor",
    "GUNSLINGER-FAN_THE_HAMMER.description": "Gasta TODA a [gold]Munição[/gold] restante (X).\nCause {Damage:diff()} de dano a inimigos aleatórios X vezes.",

    "GUNSLINGER-HIGH_NOON.title": "Acerto de Contas",
    "GUNSLINGER-HIGH_NOON.description": "Cause {Damage:diff()} de dano a TODOS os inimigos.\n[gold]Última Bala[/gold]: Cause +{BonusDamage:diff()} de dano e aplique {VulnerablePower:diff()} de [gold]Vulnerável[/gold].",

    "GUNSLINGER-RUSSIAN_ROULETTE.title": "Roleta-Russa",
    "GUNSLINGER-RUSSIAN_ROULETTE.description": "Esvazie o Tambor para receber [blue]2[/blue] de Energia e comprar {Cards:diff()} cartas.\n[gold]Tambor Vazio[/gold]: Recarga total, +[blue]1[/blue] de Energia e {PiercingAmmoPower:diff()} [gold]Balas Perfurantes[/gold].",

    "GUNSLINGER-GUNSLINGER_FORM.title": "Lenda do Oeste",
    "GUNSLINGER-GUNSLINGER_FORM.description": "Início do turno: recarregue [blue]2[/blue] de [gold]Munição[/gold], adicione [blue]1[/blue] [gold]Gatilho Leve[/gold] na [gold]Mão[/gold] e carregue [blue]1[/blue] [gold]Bala Perfurante[/gold] e [blue]1[/blue] [gold]Incendiária[/gold]."
})

print("Localization JSONs generated successfully for eng and ptb!")
