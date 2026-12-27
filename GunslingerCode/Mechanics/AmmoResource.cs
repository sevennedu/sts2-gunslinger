using BaseLib.Abstracts;
using BaseLib.Patches.Content;
using Gunslinger.GunslingerCode.Extensions;
using Godot;
using MegaCrit.Sts2.Core.Combat;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.Entities.Players;
using MegaCrit.Sts2.Core.Models;

namespace Gunslinger.GunslingerCode.Mechanics;

/// <summary>
/// Custom combat resource representing bullets loaded in the Gunslinger's revolver cylinder (Tambor / Munição).
/// Automatically registered by BaseLib to render bullet costs on cards; AmmoDisplay shows the amount.
/// </summary>
public sealed class AmmoResource() : BasicCustomResource(ResourceId, -1)
{
    public const string ResourceId = "GUNSLINGER-AMMO";
    public const int DefaultCylinderCapacity = 6;
    public const int TurnStartRounds = 3;

    public int ExtraCapacity { get; set; }
    public bool LastSpendEmptiedCylinder { get; set; }
    public bool EmptiedCylinderThisTurn { get; set; }
    public bool BrassPeacemakerTriggeredThisTurn { get; set; }
    public bool HotBarrelTriggeredThisTurn { get; set; }
    public bool ReloadedThisTurn { get; set; }
    public int ReloadCountThisTurn { get; set; }

    /// <summary>Without its own reason, BaseLib reports missing Ammo as missing Energy.</summary>
    [CustomEnum] public static UnplayableReason NotEnoughAmmo;
    public override UnplayableReason UnplayableReason => NotEnoughAmmo;

    public override string TexturePath => "charui/ammo_icon.png".ImagePath();
    public override string? IconPath => "charui/text_ammo.png".ImagePath();
    public override Color MainColor => new("D98E2B");

    // AmmoDisplay shows it above the character instead of BaseLib's counter beside the Energy.
    public override bool ShouldShowDisplay() => false;

    public override void PrepForCombat<T>(PlayerCombatState playerCombatState)
    {
        base.PrepForCombat<T>(playerCombatState);
        ExtraCapacity = 0;
        LastSpendEmptiedCylinder = false;
        EmptiedCylinderThisTurn = false;
        BrassPeacemakerTriggeredThisTurn = false;
        HotBarrelTriggeredThisTurn = false;
        ReloadedThisTurn = false;
        ReloadCountThisTurn = 0;
    }

    public override void StartOfTurnReset(PlayerCombatState playerCombatState, ICombatState combatState)
    {
        // The cylinder persists across turns, but it never starts a turn nearly empty, so a hand of shots is never dead.
        if (Amount < TurnStartRounds && Owner?.Character is Character.Gunslinger) Amount = TurnStartRounds;

        LastSpendEmptiedCylinder = false;
        EmptiedCylinderThisTurn = false;
        BrassPeacemakerTriggeredThisTurn = false;
        HotBarrelTriggeredThisTurn = false;
        ReloadedThisTurn = false;
        ReloadCountThisTurn = 0;
    }

    public override async Task<bool> Spend<T>(ICombatState combatState, AbstractModel? spender, int amount, bool optional)
    {
        int before = Amount;
        ChamberManager.SetCardFiredLastChamber(spender, false);

        bool result = await base.Spend<T>(combatState, spender, amount, optional);

        ChamberManager.SetAmmoSpentOn(spender, result ? before - Amount : 0);
        bool emptiedNow = result && before > 0 && Amount == 0;
        LastSpendEmptiedCylinder = emptiedNow;
        if (emptiedNow)
        {
            EmptiedCylinderThisTurn = true;
            ChamberManager.SetCardFiredLastChamber(spender, true);
        }

        return result;
    }
}
