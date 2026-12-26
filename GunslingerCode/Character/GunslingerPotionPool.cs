using BaseLib.Abstracts;
using Gunslinger.GunslingerCode.Extensions;
using Godot;

namespace Gunslinger.GunslingerCode.Character;

public class GunslingerPotionPool : CustomPotionPoolModel
{
    public override Color LabOutlineColor => Gunslinger.Color;
    

    public override string BigEnergyIconPath => "charui/big_energy.png".ImagePath();
    public override string TextEnergyIconPath => "charui/text_energy.png".ImagePath();
}