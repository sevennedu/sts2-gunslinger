using BaseLib.Abstracts;
using Gunslinger.GunslingerCode.Extensions;
using Godot;
using Gunslinger.GunslingerCode.Timeline;
using MegaCrit.Sts2.Core.Models;
using MegaCrit.Sts2.Core.Unlocks;

namespace Gunslinger.GunslingerCode.Character;

public class GunslingerPotionPool : CustomPotionPoolModel
{
    public override Color LabOutlineColor => Gunslinger.Color;
    

    public override string BigEnergyIconPath => "charui/big_energy.png".ImagePath();
    public override string TextEnergyIconPath => "charui/text_energy.png".ImagePath();

    public override IEnumerable<PotionModel> GetUnlockedPotions(UnlockState unlockState) =>
        unlockState.IsEpochRevealed<Gunslinger4Epoch>() ? AllPotions : [];
}
