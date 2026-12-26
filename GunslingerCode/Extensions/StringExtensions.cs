using Godot;

namespace Gunslinger.GunslingerCode.Extensions;

public static class StringExtensions
{
    public static string ImagePath(this string path)
    {
        return $"{MainFile.ResPath}/images/{path}";
    }

    public static string ScenePath(this string path)
    {
        return $"{MainFile.ResPath}/scenes/{path}";
    }

    public static string CardImagePath(this string path)
    {
        string full = $"{MainFile.ResPath}/images/card_portraits/{path}";
        if (ResourceLoader.Exists(full)) return full;

        return $"{MainFile.ResPath}/images/card_portraits/card.png";
    }

    public static string BigCardImagePath(this string path)
    {
        string full = $"{MainFile.ResPath}/images/card_portraits/big/{path}";
        if (ResourceLoader.Exists(full)) return full;

        return $"{MainFile.ResPath}/images/card_portraits/big/card.png";
    }

    public static string PowerImagePath(this string path)
    {
        string full = $"{MainFile.ResPath}/images/powers/{path}";
        if (ResourceLoader.Exists(full)) return full;

        return $"{MainFile.ResPath}/images/powers/power.png";
    }

    public static string BigPowerImagePath(this string path)
    {
        string full = $"{MainFile.ResPath}/images/powers/big/{path}";
        if (ResourceLoader.Exists(full)) return full;

        return $"{MainFile.ResPath}/images/powers/big/power.png";
    }

    public static string RelicImagePath(this string path)
    {
        string full = $"{MainFile.ResPath}/images/relics/{path}";
        if (ResourceLoader.Exists(full)) return full;

        return $"{MainFile.ResPath}/images/relics/relic.png";
    }

    public static string BigRelicImagePath(this string path)
    {
        string full = $"{MainFile.ResPath}/images/relics/big/{path}";
        if (ResourceLoader.Exists(full)) return full;

        return $"{MainFile.ResPath}/images/relics/big/relic.png";
    }

    public static string PotionImagePath(this string path)
    {
        string full = $"{MainFile.ResPath}/images/potions/{path}";
        if (ResourceLoader.Exists(full)) return full;

        return $"{MainFile.ResPath}/images/potions/potion.png";
    }

    public static string PotionOutlineImagePath(this string path)
    {
        string full = $"{MainFile.ResPath}/images/potions/outline/{path}";
        if (ResourceLoader.Exists(full)) return full;

        return $"{MainFile.ResPath}/images/potions/outline/potion.png";
    }

    public static string CharacterUiPath(this string path)
    {
        return $"{MainFile.ResPath}/images/charui/{path}";
    }
}
