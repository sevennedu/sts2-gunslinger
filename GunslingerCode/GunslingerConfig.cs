using BaseLib.Config;

namespace Gunslinger.GunslingerCode;

/// <summary>Shown in BaseLib's mod settings screen. Cosmetic and local: it changes nothing for other players.</summary>
public sealed class GunslingerConfig : SimpleModConfig
{
    public static bool ClassicLook { get; set; }
}
