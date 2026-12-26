using BaseLib.Abstracts;
using Gunslinger.GunslingerCode.Extensions;
using Godot;
using Gunslinger.GunslingerCode.Timeline;
using MegaCrit.Sts2.Core.Models;
using MegaCrit.Sts2.Core.Unlocks;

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

    protected override IEnumerable<CardModel> FilterThroughEpochs(UnlockState unlockState, IEnumerable<CardModel> cards)
    {
        var locked = new List<CardModel>();
        if (!unlockState.IsEpochRevealed<Gunslinger2Epoch>()) locked.AddRange(Gunslinger2Epoch.Cards);
        if (!unlockState.IsEpochRevealed<Gunslinger5Epoch>()) locked.AddRange(Gunslinger5Epoch.Cards);
        if (!unlockState.IsEpochRevealed<Gunslinger7Epoch>()) locked.AddRange(Gunslinger7Epoch.Cards);
        return cards.ExceptBy(locked.Select(c => c.Id), c => c.Id);
    }
}
