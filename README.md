# O Pistoleiro (The Gunslinger) — Mod para Slay the Spire 2

Mod de personagem completo para **Slay the Spire 2** (Steam `v0.115.0+`), construído em **C# (.NET 9.0)** e **Godot 4.5.1 Mono** sobre o framework **BaseLib**.

## Mecânica Inovadora: O Tambor Vivo, Última Bala & Recarga Rápida

* **Munição / Tambor (`AmmoResource` — HUD visual ao lado da Energia):** O Pistoleiro possui um revólver de **6 câmaras** (expansível até 10+ com *Bandoleira Dupla* e *Tambor de Obsidiana*). Ataques de disparo mostram custo em **Munição** ao lado do custo de Energia, e a munição **persiste entre turnos**.
* **Última Bala (*Last Chamber*):** Quando um disparo consome a última bala do tambor (levando a Munição exatamente a `0`), cartas com **[Última Bala]** brilham em dourado na mão e ativam efeitos devastadores — além de disparar a relíquia inicial **Pacificador de Latão** (+1 Energia e +1 carta na 1ª vez por turno) e detonar **Pólvora Viva** pelo dobro do dano!
* **Tambor Vazio (*Recarga Rápida*):** Cartas de recarga tática brilham em dourado quando sua Munição está em `0`, concedendo Energia extra, compra de cartas e munição bônus. Esvaziar o tambor no timing certo é o motor de combo do personagem!
* **Munições Especiais & Duelo:** Carregue **Balas Perfurantes** (+5 de dano e +1 Vulnerável por tiro) e **Balas Incendiárias** (+4 de **Pólvora Viva** explosiva por tiro), marque alvos com **Marca de Caça** e ganhe Proteção automática a cada recarga com **Sangue-Frio**.

## Conteúdo Incluso

* **Personagem Jogável (`O Pistoleiro` / `The Gunslinger`):** 72 PV iniciais, 99 Ouro, animações customizadas de combate (`Idle`, `Attack`, `Cast`, `PowerUp`, `Hurt`, `Dead`), cena de Fogueira e Mercador, retrato de seleção e ícones de mapa/HUD.
* **26 Cartas Customizadas** (4 Básicas, 1 Token, 9 Comuns, 8 Incomuns, 4 Raras) — todas com ilustrações exclusivas em `250x190` e `1000x760` HD.
* **7 Poderes Customizados** com ícones próprios (`64x64` e `256x256`).
* **3 Relíquias Customizadas** (*Pacificador de Latão*, *Espora da Sorte*, *Tambor de Obsidiana*) + **1 Poção Exclusiva** (*Tônico de Pólvora*).
* **Tradução Completa nos 17 Idiomas Oficiais do Slay the Spire 2:** `ptb`, `eng`, `spa`, `esp`, `fra`, `deu`, `ita`, `rus`, `pol`, `tur`, `ind`, `jpn`, `kor`, `zhs`, `zht`, `tha`, `ara`.

## Como Compilar e Exportar

```powershell
$env:PATH = "$env:USERPROFILE\.dotnet;$env:PATH"
dotnet publish
```
O comando `dotnet publish` compila `Gunslinger.dll`, valida todas as chaves de localização com `Alchyr.Sts2.ModAnalyzers`, copia os arquivos para `Slay the Spire 2/mods/Gunslinger/` e exporta automaticamente `Gunslinger.pck` via Godot 4.5.1 headless.
