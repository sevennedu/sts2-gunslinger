# O Pistoleiro (The Gunslinger) — Mod para Slay the Spire 2

Mod de personagem completo para **Slay the Spire 2** (Steam `v0.115.0+`), construído em **C# (.NET 9.0)** e **Godot 4.5.1 Mono** sobre o framework **BaseLib**.

![O Pistoleiro](preview/capa.jpg)

![Animações](preview/animacoes.gif)

![Munições especiais](preview/municoes.jpg)

![Cartas que gastam mais balas](preview/cartas.jpg)

## Instalação

1. Instale o [BaseLib](https://github.com/Alchyr/BaseLib-StS2) 3.4.10 ou mais novo.
2. Baixe o `.zip` em **Releases** e extraia a pasta `Gunslinger` dentro de `Slay the Spire 2/mods/`.

## Mecânica Inovadora: O Tambor Vivo, Última Bala & Recarga Rápida

* **Munição / Tambor (`AmmoResource` — tambor acima do personagem que gira e se esvazia a cada tiro):** O Pistoleiro possui um revólver de **6 câmaras** (expansível até 10+ com *Bandoleira Dupla* e *Tambor de Obsidiana*). Ataques de disparo mostram custo em **Munição** ao lado do custo de Energia, e a munição **persiste entre turnos**. Se o turno começar com menos de 3 balas, o tambor recarrega sozinho até 3.
* **Última Bala (*Last Chamber*):** Quando um disparo consome a última bala do tambor (levando a Munição exatamente a `0`), cartas com **[Última Bala]** brilham em dourado na mão e ativam efeitos devastadores — além de disparar a relíquia inicial **Pacificador de Latão** (+1 Energia e +1 carta na 1ª vez por turno) e explodir a **Pólvora Viva** pelo dobro do dano! Balas de Raio, *Acender o Pavio* e *Cartucho Explosivo* também a explodem, e um inimigo que morre com ela passa o dano aos outros.
* **Tambor Vazio (*Recarga Rápida*):** Cartas de recarga tática brilham em dourado quando sua Munição está em `0`, concedendo Energia extra, compra de cartas e munição bônus. Esvaziar o tambor no timing certo é o motor de combo do personagem!
* **Munições Especiais & Duelo:** Carregue **Balas Perfurantes** (+5 de dano no primeiro acerto e +1 Vulnerável por ataque), **Balas Incendiárias** (+6 de **Pólvora Viva** explosiva por tiro), **Balas Venenosas** (4 de Veneno), **Balas de Gelo** (1 de Fraqueza) e **Balas de Raio** (6 de dano a todos os inimigos). Elas se somam no mesmo tiro. Marque alvos com **Marca de Caça** e ganhe Proteção automática a cada recarga com **Sangue-Frio**.

## Conteúdo Incluso

* **Personagem Jogável (`O Pistoleiro` / `The Gunslinger`):** 72 PV iniciais, 99 Ouro, animações customizadas de combate (`Idle`, `Attack`, `Cast`, `PowerUp`, `Hurt`, `Dead`), cena de Fogueira e Mercador, retrato de seleção e ícones de mapa/HUD.
* **72 Cartas Customizadas** (4 Básicas, 21 Comuns, 31 Incomuns, 13 Raras, 2 Ancestrais, 1 Token), todas com ilustração própria em `250x190` e `1000x760`, no estilo das cartas do jogo. Lista completa, com custos e efeitos: [CARTAS.md](CARTAS.md).
* **Dois visuais:** o atual e o clássico, trocados por um botão na tela de seleção de personagem.
* **20 Poderes**, **8 Relíquias** e **3 Poções** com ícones próprios.
* **Trilha de Épocas** na Linha do Tempo, como a dos personagens base:

| Época | Como liberar | O que desbloqueia |
|---|---|---|
| 2 | Vencer o Ato 1 | 3 cartas |
| 3 | Vencer o Ato 2 | 3 relíquias |
| 4 | Vencer o Ato 3 | 3 poções |
| 5 | Derrotar 15 Elites | 3 cartas |
| 6 | Derrotar 15 Chefes | 3 relíquias |
| 7 | Vencer na Ascensão 1 | 3 cartas |

* **Tradução Completa nos 17 Idiomas Oficiais do Slay the Spire 2:** `ptb`, `eng`, `spa`, `esp`, `fra`, `deu`, `ita`, `rus`, `pol`, `tur`, `ind`, `jpn`, `kor`, `zhs`, `zht`, `tha`, `ara`.

## Como Compilar e Exportar

```powershell
$env:PATH = "$env:USERPROFILE\.dotnet;$env:PATH"
dotnet publish
```
O comando `dotnet publish` compila `Gunslinger.dll`, valida todas as chaves de localização com `Alchyr.Sts2.ModAnalyzers`, copia os arquivos para `Slay the Spire 2/mods/Gunslinger/` e exporta automaticamente `Gunslinger.pck` via Godot 4.5.1 headless.

## Artes e Animações

As poses do Pistoleiro e o fundo da seleção são pinturas guardadas em `tools/art/src`. O recorte, as animações e todo o resto saem de código (Python com Pillow, NumPy e OpenCV, e Chrome ou Edge para renderizar):

```powershell
python tools/art/rig.py                      # poses pintadas, cena e animações de combate
python tools/art/assets.py                   # cartas, ícones e épocas
python tools/art/charselect.py               # fundo e quadro da seleção, ícone do topo e imagem do mod
python tools/art/hud.py                      # relógio de Energia e tambor de Munição
python tools/pagina.py                       # imagens e texto da página da Steam
python tools/preview_animations.py --open    # abre as animações numa janela do Godot
```
