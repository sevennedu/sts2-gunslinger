using BaseLib.Abstracts;
using Gunslinger.GunslingerCode.Extensions;
using Godot;

namespace Gunslinger.GunslingerCode.Character;

public class GunslingerCardPool : CustomCardPoolModel
{
    public override string Title => Gunslinger.CharacterId;

    public override string BigEnergyIconPath => "charui/big_energy.png".ImagePath();
    public override string TextEnergyIconPath => "charui/text_energy.png".ImagePath();

    // Warm desert brass / copper shift on card frames
    public override float H => 0.085f;
    public override float S => 0.92f;
    public override float V => 0.96f;

    public override Color DeckEntryCardColor => Gunslinger.Color;

    public override bool IsColorless => false;
}
