using BaseLib.Abstracts;
using Gunslinger.GunslingerCode.Extensions;
using Godot;
using Gunslinger.GunslingerCode.Timeline;
using MegaCrit.Sts2.Core.Models;
using MegaCrit.Sts2.Core.Unlocks;

namespace Gunslinger.GunslingerCode.Character;

public class GunslingerRelicPool : CustomRelicPoolModel
{
    public override Color LabOutlineColor => Gunslinger.Color;

    public override string BigEnergyIconPath => "charui/big_energy.png".ImagePath();
    public override string TextEnergyIconPath => "charui/text_energy.png".ImagePath();

    public override IEnumerable<RelicModel> GetUnlockedRelics(UnlockState unlockState)
    {
        var locked = new List<RelicModel>();
        if (!unlockState.IsEpochRevealed<Gunslinger3Epoch>()) locked.AddRange(Gunslinger3Epoch.Relics);
        if (!unlockState.IsEpochRevealed<Gunslinger6Epoch>()) locked.AddRange(Gunslinger6Epoch.Relics);
        return AllRelics.ExceptBy(locked.Select(r => r.Id), r => r.Id);
    }
}
