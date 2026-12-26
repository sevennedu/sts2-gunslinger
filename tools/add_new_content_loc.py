"""Adds the texts of the second content batch (15 cards, 2 powers, 4 relics, 2 potions, 6 epochs) in the 17 languages.

Merges into the existing JSON files, so hand-tuned texts from the first batch stay as they are.
"""
import ast
import json
import os
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
LOC = os.path.join(HERE, "..", "Gunslinger", "localization")
PCK = r"C:\Program Files (x86)\Steam\steamapps\common\Slay the Spire 2\SlayTheSpire2.pck"

CARDS = ["POINT_BLANK", "TRACER_ROUND", "POWDER_KEG", "DRY_FIRE", "TRIPLE_BURST", "DEAD_OR_ALIVE", "EXPLOSIVE_SHELL",
         "COVERING_FIRE", "SCAVENGE", "POWDER_TRAIL", "TWIN_PISTOLS", "DEAD_MANS_HAND", "DESPERADO", "HELLFIRE", "FINAL_VERDICT"]
RELICS = ["WANTED_POSTER", "TINDERBOX", "LEATHER_HOLSTER", "GOLDEN_BULLET"]
POTIONS = ["SNAKE_OIL", "LIQUID_DYNAMITE"]

# cards/relics/flavor/potions/etitle/edesc follow the order of the lists above (epochs: 2 to 7).
# hero: name as it appears inside the vanilla unlockInfo sentence, with the vanilla fragment it replaces.
NEW = {
"eng": dict(
    hero=("[red]Ironclad[/red]", "[red]Gunslinger[/red]"), draw="Draw {0} cards.",
    bounty="Apply {0} [gold]Bounty Mark[/gold].", burn="Apply {0} [gold]Powder Burn[/gold].", burn_all="Apply {0} [gold]Powder Burn[/gold] to ALL enemies.",
    bounty_all="Apply {0} [gold]Bounty Mark[/gold] to ALL enemies.", strength="Gain {0} [gold]Strength[/gold].", twice="Hits twice.",
    when="Whenever you fire your [gold]Last Chamber[/gold], {0}", start="At the start of each combat, {0}",
    cards="Point Blank|Tracer Round|Powder Keg|Dry Fire|Triple Burst|Dead or Alive|Explosive Shell|Covering Fire|Scavenge|Powder Trail|Twin Pistols|Dead Man's Hand|Desperado|Hellfire|Final Verdict",
    relics="Wanted Poster|Tinderbox|Leather Holster|Golden Bullet",
    flavor="The face has been scratched out. The reward has not.|One spark is all it ever asked for.|Worn smooth by a thousand fast draws.|Too valuable to fire. He fires it anyway.",
    potions="Snake Oil|Liquid Dynamite",
    etitle="The Gunslinger|Cold Trail|Snake Oil|Powder and Ash|The Golden Bullet|The Last Duel",
    edesc="He followed a bounty into the [gold]Spire[/gold] and found the target already dead.\nThe Spire offered him a new one.|The badlands burned behind him.\nHe kept a spur, a poster and a name he no longer says aloud.|A peddler sold him a bottle against death.\nIt tasted of gunpowder. It worked.|A bullet ends one fight.\nFire ends all of them.|He cast one bullet from his first reward.\nNo matter how often he fires it, it is back in the cylinder by dawn.|At high noon, someone wearing his face was waiting.\nThey drew at the same time."),
"ptb": dict(
    hero=("[red]Rígido[/red]", "[red]Pistoleiro[/red]"), draw="Compre {0} cartas.", load_inc="Carregue {0} [gold]Balas Incendiárias[/gold].",
    bounty="Aplique {0} de [gold]Marca de Caça[/gold].", burn="Aplique {0} de [gold]Pólvora Viva[/gold].", burn_all="Aplique {0} de [gold]Pólvora Viva[/gold] a TODOS os inimigos.",
    bounty_all="Aplique {0} de [gold]Marca de Caça[/gold] a TODOS os inimigos.", strength="Receba {0} de [gold]Força[/gold].", twice="Acerta 2 vezes.",
    when="Sempre que você disparar sua [gold]Última Bala[/gold], {0}", start="No início de cada combate, {0}",
    cards="À Queima-Roupa|Bala Traçante|Barril de Pólvora|Tiro em Seco|Rajada Tripla|Vivo ou Morto|Cartucho Explosivo|Fogo de Cobertura|Vasculhar|Rastro de Pólvora|Pistolas Gêmeas|Mão do Morto|Desperado|Fogo do Inferno|Veredito Final",
    relics="Cartaz de Procurado|Caixa de Pederneira|Coldre de Couro|Bala de Ouro",
    flavor="O rosto foi riscado. A recompensa, não.|Uma faísca é tudo o que ela sempre pediu.|Gasto por mil saques rápidos.|Valiosa demais para disparar. Ele dispara mesmo assim.",
    potions="Óleo de Cobra|Dinamite Líquida",
    etitle="O Pistoleiro|Rastro Frio|Óleo de Cobra|Pólvora e Cinzas|A Bala de Ouro|O Último Duelo",
    edesc="Ele seguiu uma recompensa até o [gold]Pináculo[/gold] e encontrou o alvo já morto.\nO Pináculo lhe ofereceu outro.|As terras áridas arderam atrás dele.\nEle guardou uma espora, um cartaz e um nome que não diz mais em voz alta.|Um mascate lhe vendeu uma garrafa contra a morte.\nTinha gosto de pólvora. Funcionou.|Uma bala encerra uma luta.\nO fogo encerra todas.|Ele fundiu uma bala com sua primeira recompensa.\nNão importa quantas vezes a dispare, ao amanhecer ela está de volta no tambor.|Ao meio-dia, alguém com o rosto dele o esperava.\nOs dois sacaram ao mesmo tempo."),
"spa": dict(
    hero=("[red]Blindado[/red]", "[red]Pistolero[/red]"), draw="Roba {0} cartas.", load_inc="Carga {0} [gold]Balas Incendiarias[/gold].",
    bounty="Aplica {0} de [gold]Marca de Caza[/gold].", burn="Aplica {0} de [gold]Pólvora Viva[/gold].", burn_all="Aplica {0} de [gold]Pólvora Viva[/gold] a TODOS los enemigos.",
    bounty_all="Aplica {0} de [gold]Marca de Caza[/gold] a TODOS los enemigos.", strength="Gana {0} de [gold]Fuerza[/gold].", twice="Golpea 2 veces.",
    when="Cada vez que dispares tu [gold]Última Bala[/gold], {0}", start="Al inicio de cada combate, {0}",
    cards="A Quemarropa|Bala Trazadora|Barril de Pólvora|Disparo en Seco|Ráfaga Triple|Vivo o Muerto|Cartucho Explosivo|Fuego de Cobertura|Rebuscar|Rastro de Pólvora|Pistolas Gemelas|Mano del Muerto|Desperado|Fuego Infernal|Veredicto Final",
    relics="Cartel de Se Busca|Caja de Yesca|Funda de Cuero|Bala de Oro",
    flavor="La cara está tachada. La recompensa, no.|Una chispa es todo lo que siempre pidió.|Desgastada por mil desenfundes rápidos.|Demasiado valiosa para dispararla. Él la dispara igual.",
    potions="Aceite de Serpiente|Dinamita Líquida",
    etitle="El Pistolero|Rastro Frío|Aceite de Serpiente|Pólvora y Cenizas|La Bala de Oro|El Último Duelo",
    edesc="Siguió una recompensa hasta la [gold]Torre[/gold] y encontró a su objetivo ya muerto.\nLa Torre le ofreció otro.|Las tierras baldías ardieron a su espalda.\nConservó una espuela, un cartel y un nombre que ya no dice en voz alta.|Un buhonero le vendió una botella contra la muerte.\nSabía a pólvora. Funcionó.|Una bala termina una pelea.\nEl fuego las termina todas.|Fundió una bala con su primera recompensa.\nPor más veces que la dispare, al amanecer está de vuelta en el tambor.|Al mediodía lo esperaba alguien con su mismo rostro.\nDesenfundaron al mismo tiempo."),
"fra": dict(
    hero=("[red]Soldat de Fer[/red]", "[red]Pistolero[/red]"), draw="Piochez {0} cartes.",
    bounty="Appliquez {0} [gold]Marque de Prime[/gold].", burn="Appliquez {0} [gold]Brûlure de Poudre[/gold].", burn_all="Appliquez {0} [gold]Brûlure de Poudre[/gold] à TOUS les ennemis.",
    bounty_all="Appliquez {0} [gold]Marque de Prime[/gold] à TOUS les ennemis.", strength="Gagnez {0} [gold]Force[/gold].", twice="Frappe 2 fois.",
    when="Chaque fois que vous tirez votre [gold]Dernière Balle[/gold], {0}", start="Au début de chaque combat, {0}",
    cards="À Bout Portant|Balle Traçante|Baril de Poudre|Tir à Vide|Triple Rafale|Mort ou Vif|Cartouche Explosive|Tir de Couverture|Récupération|Traînée de Poudre|Pistolets Jumeaux|Main du Mort|Desperado|Feu de l'Enfer|Verdict Final",
    relics="Avis de Recherche|Boîte à Amadou|Étui en Cuir|Balle en Or",
    flavor="Le visage a été rayé. Pas la récompense.|Une étincelle, c'est tout ce qu'elle a jamais demandé.|Poli par mille dégainages éclair.|Trop précieuse pour être tirée. Il la tire quand même.",
    potions="Huile de Serpent|Dynamite Liquide",
    etitle="Le Pistolero|Piste Froide|Huile de Serpent|Poudre et Cendres|La Balle en Or|Le Dernier Duel",
    edesc="Il a suivi une prime jusque dans la [gold]Tour[/gold] et trouvé sa cible déjà morte.\nLa Tour lui en a offert une autre.|Les terres arides ont brûlé derrière lui.\nIl a gardé un éperon, une affiche et un nom qu'il ne prononce plus.|Un colporteur lui a vendu une bouteille contre la mort.\nElle avait un goût de poudre. Elle a marché.|Une balle met fin à un combat.\nLe feu met fin à tous.|Il a fondu une balle avec sa première prime.\nPeu importe combien de fois il la tire, elle est de retour dans le barillet à l'aube.|À midi, quelqu'un portant son visage l'attendait.\nIls ont dégainé en même temps."),
"deu": dict(
    hero=("[red]Eisernen[/red]", "[red]Revolverhelden[/red]"), draw="Ziehe {0} Karten.",
    bounty="Wende {0} [gold]Kopfgeldmal[/gold] an.", burn="Wende {0} [gold]Pulverbrand[/gold] an.", burn_all="Wende {0} [gold]Pulverbrand[/gold] auf ALLE Gegner an.",
    bounty_all="Wende {0} [gold]Kopfgeldmal[/gold] auf ALLE Gegner an.", strength="Erhalte {0} [gold]Stärke[/gold].", twice="Trifft 2-mal.",
    when="Immer wenn du deine [gold]Letzte Kugel[/gold] abfeuerst: {0}", start="Zu Beginn jedes Kampfes: {0}",
    cards="Aus nächster Nähe|Leuchtspurgeschoss|Pulverfass|Leerschuss|Dreiersalve|Tot oder lebendig|Sprenggeschoss|Deckungsfeuer|Plündern|Pulverspur|Zwillingspistolen|Hand des toten Mannes|Desperado|Höllenfeuer|Letztes Urteil",
    relics="Steckbrief|Zunderbüchse|Lederholster|Goldene Kugel",
    flavor="Das Gesicht wurde zerkratzt. Die Belohnung nicht.|Mehr als einen Funken hat sie nie verlangt.|Glatt gewetzt von tausend schnellen Zügen.|Zu wertvoll zum Abfeuern. Er tut es trotzdem.",
    potions="Schlangenöl|Flüssiges Dynamit",
    etitle="Der Revolverheld|Kalte Spur|Schlangenöl|Pulver und Asche|Die goldene Kugel|Das letzte Duell",
    edesc="Er folgte einem Kopfgeld in den [gold]Spire[/gold] und fand sein Ziel bereits tot vor.\nDer Spire bot ihm ein neues an.|Hinter ihm brannte das Ödland.\nEr behielt einen Sporn, einen Steckbrief und einen Namen, den er nicht mehr ausspricht.|Ein Hausierer verkaufte ihm eine Flasche gegen den Tod.\nSie schmeckte nach Schießpulver. Sie wirkte.|Eine Kugel beendet einen Kampf.\nFeuer beendet sie alle.|Aus seiner ersten Belohnung goss er eine Kugel.\nWie oft er sie auch abfeuert, im Morgengrauen steckt sie wieder in der Trommel.|Zur Mittagsstunde wartete jemand mit seinem Gesicht.\nSie zogen gleichzeitig."),
"ita": dict(
    hero=("l'[red]Ironclad[/red]", "il [red]Pistolero[/red]"), draw="Peschi {0} carte.",
    bounty="Applichi {0} di [gold]Marchio di Taglia[/gold].", burn="Applichi {0} di [gold]Polvere Viva[/gold].", burn_all="Applichi {0} di [gold]Polvere Viva[/gold] a TUTTI i nemici.",
    bounty_all="Applichi {0} di [gold]Marchio di Taglia[/gold] a TUTTI i nemici.", strength="Ottieni {0} di [gold]Forza[/gold].", twice="Colpisce 2 volte.",
    when="Ogni volta che spari la tua [gold]Ultima Pallottola[/gold], {0}", start="All'inizio di ogni combattimento, {0}",
    cards="A Bruciapelo|Proiettile Tracciante|Barile di Polvere|Colpo a Vuoto|Tripla Raffica|Vivo o Morto|Cartuccia Esplosiva|Fuoco di Copertura|Rovistare|Scia di Polvere|Pistole Gemelle|Mano del Morto|Desperado|Fuoco Infernale|Verdetto Finale",
    relics="Manifesto da Ricercato|Scatola dell'Esca|Fondina di Cuoio|Pallottola d'Oro",
    flavor="Il volto è stato graffiato via. La ricompensa no.|Una scintilla è tutto ciò che ha mai chiesto.|Levigata da mille estrazioni fulminee.|Troppo preziosa per spararla. Lui la spara lo stesso.",
    potions="Olio di Serpente|Dinamite Liquida",
    etitle="Il Pistolero|Pista Fredda|Olio di Serpente|Polvere e Cenere|La Pallottola d'Oro|L'Ultimo Duello",
    edesc="Seguì una taglia fin dentro la [gold]Guglia[/gold] e trovò il bersaglio già morto.\nLa Guglia gliene offrì un altro.|Le terre aride bruciarono alle sue spalle.\nTenne uno sperone, un manifesto e un nome che non pronuncia più.|Un ambulante gli vendette una bottiglia contro la morte.\nSapeva di polvere da sparo. Funzionò.|Una pallottola chiude uno scontro.\nIl fuoco li chiude tutti.|Fuse una pallottola con la sua prima taglia.\nPer quante volte la spari, all'alba è di nuovo nel tamburo.|A mezzogiorno lo aspettava qualcuno con il suo stesso volto.\nEstrassero nello stesso istante."),
"rus": dict(
    hero=("[red]Латоносца[/red]", "[red]Стрелка[/red]"), draw="Вы берете {0} карты.",
    bounty="Накладывает {0} [gold]Метки охотника[/gold].", burn="Накладывает {0} [gold]Порохового ожога[/gold].", burn_all="Накладывает {0} [gold]Порохового ожога[/gold] на ВСЕХ врагов.",
    bounty_all="Накладывает {0} [gold]Метки охотника[/gold] на ВСЕХ врагов.", strength="Дает {0} [gold]силы[/gold].", twice="Попадает дважды.",
    when="Каждый раз, когда вы выпускаете [gold]Последний патрон[/gold], {0}", start="В начале каждого боя {0}",
    cards="В упор|Трассирующая пуля|Пороховая бочка|Осечка|Тройная очередь|Живым или мертвым|Разрывной патрон|Огонь прикрытия|Сбор трофеев|Пороховая дорожка|Парные пистолеты|Рука мертвеца|Десперадо|Адское пламя|Последний приговор",
    relics="Плакат о розыске|Огниво|Кожаная кобура|Золотая пуля",
    flavor="Лицо зацарапано. Награда осталась.|Одна искра. Больше ей ничего и не нужно.|Истерта тысячей быстрых выхватываний.|Слишком ценная, чтобы стрелять. Но он все равно стреляет.",
    potions="Змеиное масло|Жидкий динамит",
    etitle="Стрелок|Остывший след|Змеиное масло|Порох и пепел|Золотая пуля|Последняя дуэль",
    edesc="Погоня за наградой привела его в [gold]Шпиль[/gold], но цель была уже мертва.\nШпиль предложил ему новую.|Пустоши горели у него за спиной.\nОн сохранил шпору, плакат и имя, которое больше не произносит вслух.|Торговец продал ему бутылку от смерти.\nНа вкус она была как порох. Она помогла.|Пуля заканчивает один бой.\nОгонь заканчивает все.|Из первой награды он отлил пулю.\nСколько бы раз он ею ни стрелял, к рассвету она снова в барабане.|В полдень его ждал кто-то с его собственным лицом.\nОни выхватили оружие одновременно."),
"pol": dict(
    hero=("[red]Pancernikiem[/red]", "[red]Rewolwerowcem[/red]"), draw="Dobierz {0} karty.",
    bounty="Nałóż {0} pkt. [gold]Znaku Łowcy[/gold].", burn="Nałóż {0} pkt. [gold]Prochowego Żaru[/gold].", burn_all="Nałóż {0} pkt. [gold]Prochowego Żaru[/gold] na WSZYSTKICH wrogów.",
    bounty_all="Nałóż {0} pkt. [gold]Znaku Łowcy[/gold] na WSZYSTKICH wrogów.", strength="Zyskaj {0} pkt. [gold]Siły[/gold].", twice="Trafia 2 razy.",
    when="Za każdym razem, gdy wystrzelisz [gold]Ostatni Nabój[/gold], {0}", start="Na początku każdej walki {0}",
    cards="Z Bliska|Pocisk Smugowy|Beczka Prochu|Strzał na Sucho|Potrójna Seria|Żywy lub Martwy|Nabój Wybuchowy|Ogień Osłonowy|Przeszukanie|Ścieżka Prochu|Bliźniacze Pistolety|Ręka Umarlaka|Desperado|Ogień Piekielny|Ostateczny Wyrok",
    relics="List Gończy|Krzesiwo|Skórzana Kabura|Złota Kula",
    flavor="Twarz wydrapano. Nagrody nie.|Jedna iskra to wszystko, o co kiedykolwiek prosiło.|Wytarta przez tysiąc szybkich dobyć.|Zbyt cenna, by ją wystrzelić. On i tak to robi.",
    potions="Olej z Węża|Płynny Dynamit",
    etitle="Rewolwerowiec|Zimny Trop|Olej z Węża|Proch i Popiół|Złota Kula|Ostatni Pojedynek",
    edesc="Ścigając nagrodę, trafił do [gold]Iglicy[/gold] i zastał swój cel martwy.\nIglica zaproponowała mu nowy.|Pustkowia płonęły za jego plecami.\nZachował ostrogę, list gończy i imię, którego nie wymawia już na głos.|Domokrążca sprzedał mu butelkę przeciw śmierci.\nSmakowała prochem. Zadziałała.|Kula kończy jedną walkę.\nOgień kończy wszystkie.|Z pierwszej nagrody odlał jedną kulę.\nIle razy by jej nie wystrzelił, o świcie znów tkwi w bębenku.|W samo południe czekał na niego ktoś o jego twarzy.\nDobyli broni w tej samej chwili."),
"tur": dict(
    hero=("[red]Demirkaplı[/red]", "[red]Silahşör[/red]"), draw="{0} kart çek.",
    bounty="{0} [gold]Av İşareti[/gold] uygula.", burn="{0} [gold]Barut Yanığı[/gold] uygula.", burn_all="TÜM düşmanlara {0} [gold]Barut Yanığı[/gold] uygula.",
    bounty_all="TÜM düşmanlara {0} [gold]Av İşareti[/gold] uygula.", strength="{0} [gold]Kuvvet[/gold] kazan.", twice="2 kez vurur.",
    when="[gold]Son Mermi[/gold] her ateşlendiğinde {0}", start="Her savaşın başında {0}",
    cards="Burun Buruna|İzli Mermi|Barut Fıçısı|Boş Tetik|Üçlü Atış|Ölü ya da Diri|Patlayıcı Fişek|Koruma Ateşi|Yağmala|Barut İzi|İkiz Tabancalar|Ölü Adamın Eli|Desperado|Cehennem Ateşi|Son Hüküm",
    relics="Aranıyor İlanı|Kav Kutusu|Deri Kılıf|Altın Kurşun",
    flavor="Yüz kazınmış. Ödül duruyor.|Tek istediği bir kıvılcımdı.|Bin hızlı çekişle aşınıp pürüzsüzleşmiş.|Ateşlenemeyecek kadar değerli. O yine de ateşliyor.",
    potions="Yılan Yağı|Sıvı Dinamit",
    etitle="Silahşör|Soğuk İz|Yılan Yağı|Barut ve Kül|Altın Kurşun|Son Düello",
    edesc="Bir ödülün peşinden [gold]Spire[/gold]'a girdi ve hedefini çoktan ölmüş buldu.\nSpire ona yenisini sundu.|Çorak topraklar arkasında yandı.\nBir mahmuz, bir ilan ve artık yüksek sesle söylemediği bir isim sakladı.|Bir seyyar satıcı ona ölüme karşı bir şişe sattı.\nTadı barut gibiydi. İşe yaradı.|Bir kurşun bir dövüşü bitirir.\nAteş hepsini bitirir.|İlk ödülünden tek bir kurşun döktü.\nKaç kez ateşlerse ateşlesin, şafakta yine toptadır.|Öğle vakti, onun yüzünü taşıyan biri bekliyordu.\nSilahlarını aynı anda çektiler."),
"ind": dict(
    hero=("[red]Ironclad[/red]", "[red]Penembak[/red]"), draw="Ambil {0} kartu.",
    bounty="Terapkan {0} [gold]Tanda Buronan[/gold].", burn="Terapkan {0} [gold]Luka Mesiu[/gold].", burn_all="Terapkan {0} [gold]Luka Mesiu[/gold] ke SEMUA musuh.",
    bounty_all="Terapkan {0} [gold]Tanda Buronan[/gold] ke SEMUA musuh.", strength="Dapatkan {0} [gold]Kekuatan[/gold].", twice="Mengenai 2 kali.",
    when="Setiap kali kamu menembakkan [gold]Peluru Terakhir[/gold], {0}", start="Di awal setiap pertarungan, {0}",
    cards="Jarak Dekat|Peluru Suar|Tong Mesiu|Tembakan Kosong|Tembakan Tiga Kali|Hidup atau Mati|Peluru Peledak|Tembakan Perlindungan|Memulung|Jejak Mesiu|Pistol Kembar|Tangan Orang Mati|Desperado|Api Neraka|Putusan Akhir",
    relics="Poster Buronan|Kotak Pemantik|Sarung Pistol Kulit|Peluru Emas",
    flavor="Wajahnya sudah dicoret. Hadiahnya belum.|Hanya satu percikan yang pernah dimintanya.|Halus karena seribu cabutan cepat.|Terlalu berharga untuk ditembakkan. Ia tetap menembakkannya.",
    potions="Minyak Ular|Dinamit Cair",
    etitle="Sang Penembak|Jejak Dingin|Minyak Ular|Mesiu dan Abu|Peluru Emas|Duel Terakhir",
    edesc="Ia mengejar buronan ke dalam [gold]Spire[/gold] dan menemukan targetnya sudah mati.\nSpire menawarinya target baru.|Tanah tandus terbakar di belakangnya.\nIa menyimpan sebuah taji, selembar poster, dan nama yang tak lagi ia ucapkan.|Seorang penjaja menjual sebotol penangkal kematian kepadanya.\nRasanya seperti mesiu. Ternyata manjur.|Peluru mengakhiri satu pertarungan.\nApi mengakhiri semuanya.|Ia menempa satu peluru dari hadiah pertamanya.\nBerapa kali pun ditembakkan, saat fajar peluru itu kembali ke silinder.|Tepat tengah hari, seseorang dengan wajahnya telah menunggu.\nMereka mencabut pistol bersamaan."),
"jpn": dict(
    hero=("[red]アイアンクラッド[/red]", "[red]ガンスリンガー[/red]"), draw="カードを{0}枚引く。",
    bounty="[gold]賞金首の刻印[/gold]{0}を付与する。", burn="[gold]火薬燃焼[/gold]{0}を付与する。", burn_all="敵全体に[gold]火薬燃焼[/gold]{0}を付与する。",
    bounty_all="敵全体に[gold]賞金首の刻印[/gold]{0}を付与する。", strength="[gold]筋力[/gold]{0}を得る。", twice="2回ヒットする。",
    when="[gold]ラストバレット[/gold]を撃つたび、{0}", start="戦闘開始時、{0}",
    cards="零距離射撃|曳光弾|火薬樽|空撃ち|三連射|生死問わず|炸裂弾|援護射撃|弾拾い|火薬の導線|二丁拳銃|死者の手札|デスペラード|業火|最後の審判",
    relics="手配書|火口箱|革のホルスター|黄金の弾丸",
    flavor="顔は削り取られている。賞金額はそのままだ。|求めるのは、いつも火花ひとつだけ。|千度の早撃ちで滑らかに擦り切れている。|撃つには惜しい。それでも彼は撃つ。",
    potions="ガマの油|液体ダイナマイト",
    etitle="ガンスリンガー|消えた足跡|ガマの油|火薬と灰|黄金の弾丸|最後の決闘",
    edesc="賞金首を追って[gold]スパイア[/gold]に入ったが、標的はすでに死んでいた。\nスパイアは新たな標的を差し出した。|荒野は彼の背後で燃えた。\n残したのは拍車と手配書、そしてもう口にしない名前だけ。|行商人が、死を遠ざける瓶を売りつけた。\n火薬の味がした。効き目はあった。|弾丸は一つの戦いを終わらせる。\n炎はすべてを終わらせる。|最初の賞金を溶かし、一発の弾丸を鋳た。\n何度撃っても、夜明けにはシリンダーに戻っている。|正午、自分と同じ顔の男が待っていた。\n二人は同時に銃を抜いた。"),
"kor": dict(
    hero=("[red]아이언클래드[/red]", "[red]총잡이[/red]"), draw="카드를 {0}장 뽑습니다.",
    bounty="[gold]현상금 표식[/gold]을 {0} 부여합니다.", burn="[gold]화약 작열[/gold]을 {0} 부여합니다.", burn_all="적 전체에게 [gold]화약 작열[/gold]을 {0} 부여합니다.",
    bounty_all="적 전체에게 [gold]현상금 표식[/gold]을 {0} 부여합니다.", strength="[gold]힘[/gold]을 {0} 얻습니다.", twice="2번 적중합니다.",
    when="[gold]마지막 탄환[/gold]을 발사할 때마다 {0}", start="전투 시작 시 {0}",
    cards="영거리 사격|예광탄|화약통|빈 총 쏘기|삼연발|생사 불문|폭발탄|엄호 사격|탄피 줍기|화약 자취|쌍권총|죽은 자의 패|데스페라도|지옥불|최후의 판결",
    relics="현상수배 전단|부싯깃 통|가죽 권총집|황금 탄환",
    flavor="얼굴은 긁혀 지워졌다. 현상금은 그대로다.|바라는 것은 언제나 불꽃 하나뿐.|천 번의 속사로 매끈하게 닳았다.|쏘기에는 너무 귀하다. 그래도 그는 쏜다.",
    potions="뱀 기름|액체 다이너마이트",
    etitle="총잡이|식어 버린 흔적|뱀 기름|화약과 재|황금 탄환|마지막 결투",
    edesc="그는 현상금을 쫓아 [gold]첨탑[/gold]에 들어섰지만 목표는 이미 죽어 있었습니다.\n첨탑은 새로운 목표를 내밀었습니다.|황무지가 그의 등 뒤에서 불탔습니다.\n그는 박차 하나와 전단 한 장, 더는 입에 담지 않는 이름만 간직했습니다.|행상인이 죽음을 막는 병을 팔았습니다.\n화약 맛이 났습니다. 효과는 있었습니다.|탄환은 하나의 싸움을 끝냅니다.\n불은 모든 싸움을 끝냅니다.|그는 첫 현상금을 녹여 탄환 하나를 만들었습니다.\n몇 번을 쏘아도 새벽이면 실린더에 돌아와 있습니다.|정오에 그와 같은 얼굴을 한 자가 기다리고 있었습니다.\n둘은 동시에 총을 뽑았습니다."),
"zhs": dict(
    hero=("[red]铁甲战士[/red]", "[red]枪手[/red]"), draw="抽{0}张牌。",
    bounty="给予{0}层[gold]悬赏印记[/gold]。", burn="给予{0}层[gold]火药灼烧[/gold]。", burn_all="给予所有敌人{0}层[gold]火药灼烧[/gold]。",
    bounty_all="给予所有敌人{0}层[gold]悬赏印记[/gold]。", strength="获得{0}点[gold]力量[/gold]。", twice="命中两次。",
    when="每当你射出[gold]最后一发[/gold]时，{0}", start="每场战斗开始时，{0}",
    cards="抵近射击|曳光弹|火药桶|空枪|三连发|生死不论|爆裂弹|火力掩护|搜刮|火药引线|双枪|死人之手|亡命之徒|地狱火|最终裁决",
    relics="通缉令|火绒盒|皮枪套|黄金子弹",
    flavor="脸被划掉了，赏金没有。|它要的从来只是一点火星。|被千百次快拔磨得光滑。|贵重得不该射出去。他还是射了。",
    potions="蛇油|液体炸药",
    etitle="枪手|冷却的踪迹|蛇油|火药与灰烬|黄金子弹|最后的决斗",
    edesc="他追着一份悬赏走进[gold]高塔[/gold]，却发现目标早已死去。\n高塔给了他一个新的目标。|荒原在他身后燃烧。\n他只留下一枚马刺、一张通缉令，和一个不再说出口的名字。|小贩卖给他一瓶抵御死亡的药。\n味道像火药。它奏效了。|子弹结束一场战斗。\n火焰结束所有战斗。|他用第一笔赏金铸了一颗子弹。\n无论射出多少次，黎明时它总会回到弹巢。|正午时分，一个长着他面孔的人在等他。\n两人同时拔枪。"),
"zht": dict(
    hero=("[red]鐵甲戰士[/red]", "[red]槍手[/red]"), draw="抽 {0} 張牌。",
    bounty="施加 {0} 層[gold]懸賞印記[/gold]。", burn="施加 {0} 層[gold]火藥灼燒[/gold]。", burn_all="對所有敵人施加 {0} 層[gold]火藥灼燒[/gold]。",
    bounty_all="對所有敵人施加 {0} 層[gold]懸賞印記[/gold]。", strength="獲得 {0} 點[gold]力量[/gold]。", twice="命中兩次。",
    when="每當你射出[gold]最後一發[/gold]時，{0}", start="每場戰鬥開始時，{0}",
    cards="抵近射擊|曳光彈|火藥桶|空槍|三連發|生死不論|爆裂彈|火力掩護|搜刮|火藥引線|雙槍|死人之手|亡命之徒|地獄火|最終裁決",
    relics="通緝令|火絨盒|皮槍套|黃金子彈",
    flavor="臉被劃掉了，賞金沒有。|它要的從來只是一點火星。|被千百次快拔磨得光滑。|貴重得不該射出去。他還是射了。",
    potions="蛇油|液體炸藥",
    etitle="槍手|冷卻的蹤跡|蛇油|火藥與灰燼|黃金子彈|最後的決鬥",
    edesc="他追著一份懸賞走進[gold]尖塔[/gold]，卻發現目標早已死去。\n尖塔給了他一個新的目標。|荒原在他身後燃燒。\n他只留下一枚馬刺、一張通緝令，和一個不再說出口的名字。|小販賣給他一瓶抵禦死亡的藥。\n味道像火藥。它奏效了。|子彈結束一場戰鬥。\n火焰結束所有戰鬥。|他用第一筆賞金鑄了一顆子彈。\n無論射出多少次，黎明時它總會回到彈巢。|正午時分，一個長著他面孔的人在等他。\n兩人同時拔槍。"),
"tha": dict(
    hero=None, draw="จั่วการ์ด {0} ใบ",
    bounty="สร้าง {0} [gold]ตราค่าหัว[/gold]", burn="สร้าง {0} [gold]เพลิงดินปืน[/gold]", burn_all="สร้าง {0} [gold]เพลิงดินปืน[/gold] แก่ศัตรูทั้งหมด",
    bounty_all="สร้าง {0} [gold]ตราค่าหัว[/gold] แก่ศัตรูทั้งหมด", strength="ได้รับ {0} [gold]ความแข็งแรง[/gold]", twice="โจมตี 2 ครั้ง",
    when="ทุกครั้งที่ยิง [gold]กระสุนนัดสุดท้าย[/gold] {0}", start="เมื่อเริ่มการต่อสู้แต่ละครั้ง {0}",
    cards="ยิงเผาขน|กระสุนส่องวิถี|ถังดินปืน|ยิงเปล่า|ยิงสามนัด|จับเป็นหรือตาย|กระสุนระเบิด|ยิงคุ้มกัน|เก็บกวาด|รอยดินปืน|ปืนคู่|ไพ่คนตาย|เดสเพอราโด|เพลิงนรก|คำตัดสินสุดท้าย",
    relics="ประกาศจับ|กล่องจุดไฟ|ซองปืนหนัง|กระสุนทอง",
    flavor="ใบหน้าถูกขูดออก แต่เงินรางวัลยังอยู่|ขอเพียงประกายไฟเดียวเท่านั้น|เรียบลื่นจากการชักปืนนับพันครั้ง|มีค่าเกินกว่าจะยิง แต่เขาก็ยิงอยู่ดี",
    potions="น้ำมันงู|ไดนาไมต์เหลว",
    etitle="มือปืน|ร่องรอยที่เย็นชืด|น้ำมันงู|ดินปืนและเถ้าถ่าน|กระสุนทอง|การดวลครั้งสุดท้าย",
    edesc="เขาตามค่าหัวเข้าไปใน [gold]Spire[/gold] และพบว่าเป้าหมายตายไปแล้ว\nSpire จึงมอบเป้าหมายใหม่ให้เขา|ดินแดนรกร้างลุกไหม้อยู่เบื้องหลัง\nเขาเก็บเดือยรองเท้า ประกาศจับ และชื่อที่ไม่เอ่ยออกมาอีก|พ่อค้าเร่ขายขวดยากันตายให้เขา\nมันมีรสดินปืน และมันได้ผล|กระสุนจบการต่อสู้ได้หนึ่งครั้ง\nไฟจบได้ทุกครั้ง|เขาหล่อกระสุนหนึ่งนัดจากเงินรางวัลแรก\nไม่ว่าจะยิงกี่ครั้ง รุ่งเช้ามันก็กลับมาอยู่ในลูกโม่|ตอนเที่ยงวัน มีคนที่มีใบหน้าเหมือนเขารออยู่\nทั้งสองชักปืนพร้อมกัน",
    unlock=["เอาชนะ[gold]องก์[/gold] [blue]1[/blue] ด้วย[red]มือปืน[/red]", "เอาชนะ[gold]องก์[/gold] [blue]2[/blue] ด้วย[red]มือปืน[/red]", "เอาชนะ[gold]องก์[/gold] [blue]3[/blue] ด้วย[red]มือปืน[/red]",
            "กำจัด[purple]อีลีท[/purple] [blue]15[/blue] ตัวด้วย[red]มือปืน[/red]", "กำจัด[red]บอส[/red] [blue]15[/blue] ตัวด้วย[red]มือปืน[/red]", "ชนะ [red]Ascension[/red] [blue]1[/blue] ด้วย[red]มือปืน[/red]"]),
"ara": dict(
    hero=("[red]المدرع[/red]", "[red]حامل السلاح[/red]"), draw="اسحب {0} بطاقات.",
    bounty="طبّق {0} [gold]علامة الصيد[/gold].", burn="طبّق {0} [gold]احتراق البارود[/gold].", burn_all="طبّق {0} [gold]احتراق البارود[/gold] على جميع الأعداء.",
    bounty_all="طبّق {0} [gold]علامة الصيد[/gold] على جميع الأعداء.", strength="اكسب {0} [gold]قوة[/gold].", twice="تصيب مرتين.",
    when="كلما أطلقت [gold]الطلقة الأخيرة[/gold]، {0}", start="في بداية كل قتال، {0}",
    cards="من مسافة صفر|طلقة خطاطة|برميل البارود|إطلاق فارغ|رشقة ثلاثية|حيًا أو ميتًا|قذيفة متفجرة|نيران التغطية|تنقيب|أثر البارود|مسدسان توأمان|يد الرجل الميت|الخارج عن القانون|نار الجحيم|الحكم الأخير",
    relics="ملصق مطلوب|علبة القدح|جراب جلدي|الرصاصة الذهبية",
    flavor="خُدش الوجه. أما المكافأة فلا.|شرارة واحدة هي كل ما طلبته يومًا.|صقلته ألف سحبة سريعة.|أثمن من أن تُطلق. لكنه يطلقها على أي حال.",
    potions="زيت الأفعى|ديناميت سائل",
    etitle="حامل السلاح|أثر بارد|زيت الأفعى|بارود ورماد|الرصاصة الذهبية|المبارزة الأخيرة",
    edesc="تبع مكافأة إلى داخل [gold]Spire[/gold] فوجد هدفه ميتًا.\nفعرض عليه Spire هدفًا جديدًا.|احترقت الأراضي القاحلة خلفه.\nاحتفظ بمهماز وملصق واسم لم يعد ينطق به.|باعه بائع متجول زجاجة ضد الموت.\nكان طعمها كالبارود. وقد نجحت.|الرصاصة تنهي قتالًا واحدًا.\nوالنار تنهيها جميعًا.|سبك رصاصة من مكافأته الأولى.\nومهما أطلقها، تعود إلى الأسطوانة عند الفجر.|عند الظهيرة كان ينتظره شخص يحمل وجهه.\nسحبا سلاحيهما في اللحظة نفسها."),
}
NEW["esp"] = dict(NEW["spa"], hero=("[red]El Blindado[/red]", "[red]El Pistolero[/red]"), draw="Robas {0} cartas.",
    bounty="Aplicas {0} de [gold]Marca de Caza[/gold].", burn="Aplicas {0} de [gold]Pólvora Viva[/gold].", burn_all="Aplicas {0} de [gold]Pólvora Viva[/gold] a TODOS los enemigos.",
    bounty_all="Aplicas {0} de [gold]Marca de Caza[/gold] a TODOS los enemigos.", strength="Obtienes {0} de [gold]fuerza[/gold].")


def base_templates():
    """The first batch's per-language sentence templates (LANGS plus the esp overrides)."""
    tree = ast.parse(open(os.path.join(HERE, "gen_all_17_langs.py"), encoding="utf-8").read())
    langs = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "LANGS")
    esp = next(ast.literal_eval(n.value.args[0]) for n in tree.body
               if isinstance(n, ast.Expr) and isinstance(n.value, ast.Call) and ast.unparse(n.value.func) == "esp.update")
    langs["esp"] = {**langs["spa"], **esp}
    return langs


def vanilla_epochs():
    """The game's own unlock sentences, so ours read the same in every language."""
    found = {}
    with open(PCK, "rb") as f:
        f.seek(20)
        _, base = struct.unpack("<IQ", f.read(12))
        f.seek(struct.unpack("<Q", f.read(8))[0])
        for _ in range(struct.unpack("<I", f.read(4))[0]):
            path = f.read(struct.unpack("<I", f.read(4))[0]).rstrip(b"\0").decode("utf-8")
            offset, size = struct.unpack("<QQ", f.read(16))
            f.read(20)
            if path.endswith("/epochs.json"):
                pos = f.tell()
                f.seek(base + offset)
                found[path.split("/")[-2]] = json.loads(f.read(size).decode("utf-8-sig"))
                f.seek(pos)
    return found


def merge(lang, table, entries):
    path = os.path.join(LOC, lang, table + ".json")
    data = json.load(open(path, encoding="utf-8-sig")) if os.path.exists(path) else {}
    data.update(entries)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def main():
    base, vanilla = base_templates(), vanilla_epochs()
    assert set(NEW) == set(os.listdir(LOC)), set(NEW) ^ set(os.listdir(LOC))
    for lang, n in NEW.items():
        t = {**base[lang], **n}
        var = lambda name: "{%s:diff()}" % name
        blue = lambda v: f"[blue]{v}[/blue]"
        colon = "：" if lang in ("jpn", "zhs", "zht") else ": "
        tag = lambda key, text: f"[gold]{t[key]}[/gold]{colon}{text}"

        def after(prefix, sentence):
            # Scripts without case are unaffected; "TODOS"/"ALL"-style openings and German imperatives after a colon stay capitalised.
            if prefix.split("{0}")[0].endswith((", ", "боя ", "walki ")):
                sentence = sentence[0].lower() + sentence[1:]
            return prefix.replace("{0}", sentence)

        dmg, block, burn, bounty, ammo = var("Damage"), var("Block"), var("PowderBurnPower"), var("BountyMarkPower"), var("AmmoGain")
        hair = t["add_hair"].format(var("Triggers"))
        times = t["deal_times"].format(dmg, var("HitCount"))
        trail = lambda v: after(t["when"], t["burn_all"].format(v))
        desperado = lambda v: after(t["when"], t["strength"].format(v))
        text = [
            [t["deal"].format(dmg), tag("last", t["gain_block"].format(block))],
            [t["deal"].format(dmg), t["bounty"].format(bounty)],
            [t["burn_all"].format(burn)],
            [t["gain_block"].format(block), tag("empty", t["draw"].format(var("Cards")))],
            [times],
            [t["bounty"].format(bounty), t["burn"].format(burn)],
            [t["deal_all"].format(dmg), t["burn_all"].format(burn)],
            [t["deal_all"].format(dmg), t["gain_block"].format(block)],
            [t["reload_n"].format(ammo), t["draw"].format(var("Cards"))],
            [trail(var("PowderTrailPower"))],
            [times, tag("last", hair)],
            [hair],
            [desperado(var("DesperadoPower"))],
            [t["deal_all"].format(dmg), t["burn_all"].format(burn)],
            [t["deal"].format(dmg), tag("last", t["twice"])],
        ]
        titles = n["cards"].split("|")
        assert len(titles) == len(CARDS) == len(text), lang
        cards = {}
        for cid, title, lines in zip(CARDS, titles, text):
            cards[f"GUNSLINGER-{cid}.title"] = title
            cards[f"GUNSLINGER-{cid}.description"] = "\n".join(lines)
        merge(lang, "cards", cards)

        powers = {}
        for cid, make in (("POWDER_TRAIL", trail), ("DESPERADO", desperado)):
            powers[f"GUNSLINGER-{cid}_POWER.title"] = titles[CARDS.index(cid)]
            powers[f"GUNSLINGER-{cid}_POWER.description"] = make("X")
            powers[f"GUNSLINGER-{cid}_POWER.smartDescription"] = make(blue("{Amount}"))
        merge(lang, "powers", powers)

        effects = [
            after(t["start"], t["bounty_all"].format(blue(3))),
            after(t["start"], t["load_inc"].format(blue(2))),
            after(t["start"], t["add_hair"].format(blue(1))),
            after(t["when"], t["deal_all"].format(blue("{Damage}"))),
        ]
        relics = {}
        for rid, title, effect, flavor in zip(RELICS, n["relics"].split("|"), effects, n["flavor"].split("|"), strict=True):
            relics[f"GUNSLINGER-{rid}.title"] = title
            relics[f"GUNSLINGER-{rid}.description"] = effect
            relics[f"GUNSLINGER-{rid}.flavor"] = flavor
        merge(lang, "relics", relics)

        effects = [t["reload_n"].format(blue(3)) + "\n" + t["draw"].format(blue(2)), t["burn_all"].format(blue(12))]
        potions = {}
        for pid, title, effect in zip(POTIONS, n["potions"].split("|"), effects, strict=True):
            potions[f"GUNSLINGER-{pid}.title"] = title
            potions[f"GUNSLINGER-{pid}.description"] = effect
        merge(lang, "potions", potions)

        etitles = n["etitle"].split("|")
        epochs = {"STORY_GUNSLINGER": etitles[0]}
        for i, title, desc in zip(range(2, 8), etitles, n["edesc"].split("|"), strict=True):
            if n["hero"]:
                source, (old, new) = vanilla[lang][f"IRONCLAD{i}_EPOCH.unlockInfo"], n["hero"]
                assert old in source, (lang, i, source)
                info = source.replace(old, new)
            else:
                info = n["unlock"][i - 2]
            epochs.update({f"GUNSLINGER{i}_EPOCH.title": title, f"GUNSLINGER{i}_EPOCH.description": desc, f"GUNSLINGER{i}_EPOCH.unlockInfo": info})
        merge(lang, "epochs", epochs)
    print("ok:", len(NEW), "languages")


if __name__ == "__main__":
    main()
