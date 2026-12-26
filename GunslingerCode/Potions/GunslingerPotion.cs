using BaseLib.Abstracts;
using BaseLib.Extensions;
using BaseLib.Utils;
using Gunslinger.GunslingerCode.Character;
using Gunslinger.GunslingerCode.Extensions;

namespace Gunslinger.GunslingerCode.Potions;

[Pool(typeof(GunslingerPotionPool))]
public abstract class GunslingerPotion : CustomPotionModel
{
	public override string? CustomPackedImagePath =>
		$"{Id.Entry.RemovePrefix().ToLowerInvariant()}.png".PotionImagePath();
	public override string? CustomPackedOutlinePath =>
		$"{Id.Entry.RemovePrefix().ToLowerInvariant()}.png".PotionOutlineImagePath();
}