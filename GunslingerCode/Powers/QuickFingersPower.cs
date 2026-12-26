using BaseLib.Abstracts;
using Gunslinger.GunslingerCode.Cards;
using MegaCrit.Sts2.Core.Models.Powers;

namespace Gunslinger.GunslingerCode.Powers;

/// <summary>Dexterity that goes away at the end of the turn.</summary>
public sealed class QuickFingersPower : CustomTemporaryPowerModelWrapper<QuickFingers, DexterityPower>;
