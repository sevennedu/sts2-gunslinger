using MegaCrit.Sts2.Core.Models;

namespace Gunslinger.GunslingerCode.Relics;

/// <summary>What the Touch of Orobas turns the Brass Peacemaker into.</summary>
public sealed class GoldenPeacemaker : BrassPeacemaker
{
    protected override int Reward => 2;

    public override RelicModel? GetUpgradeReplacement() => null;
}
