using BaseLib.Abstracts;
using Gunslinger.GunslingerCode.Cards;
using MegaCrit.Sts2.Core.Localization;
using MegaCrit.Sts2.Core.Models.Powers;

namespace Gunslinger.GunslingerCode.Powers;

/// <summary>Dexterity that goes away at the end of the turn.</summary>
public sealed class QuickFingersPower : CustomTemporaryPowerModelWrapper<QuickFingers, DexterityPower>
{
    // The game's own text, in every language; BaseLib's is a generic one in English only.
    public override LocString Description => new("powers", "TEMPORARY_DEXTERITY_POWER.description");
    protected override string SmartDescriptionLocKey => "TEMPORARY_DEXTERITY_POWER.smartDescription";
}
