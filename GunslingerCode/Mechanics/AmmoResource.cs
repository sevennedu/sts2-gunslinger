using BaseLib.Abstracts;
using Gunslinger.GunslingerCode.Extensions;
using Godot;
using MegaCrit.Sts2.Core.Combat;
using MegaCrit.Sts2.Core.Entities.Players;
using MegaCrit.Sts2.Core.Models;

namespace Gunslinger.GunslingerCode.Mechanics;

/// <summary>
/// Custom combat resource representing bullets loaded in the Gunslinger's revolver cylinder (Tambor / Munição).
/// Automatically registered by BaseLib to display next to the Energy Orb and render bullet costs on cards.
/// </summary>
public sealed class AmmoResource() : BasicCustomResource(ResourceId, -1)
{
    public const string ResourceId = "GUNSLINGER-AMMO";
    public const int DefaultCylinderCapacity = 6;

    public int ExtraCapacity { get; set; }
    public bool LastSpendEmptiedCylinder { get; set; }
    public bool EmptiedCylinderThisTurn { get; set; }
    public bool BrassPeacemakerTriggeredThisTurn { get; set; }
    public bool ReloadedThisTurn { get; set; }
    public int ReloadCountThisTurn { get; set; }

    public override string TexturePath => "charui/ammo_icon.png".ImagePath();
    public override string? IconPath => "charui/text_ammo.png".ImagePath();
    public override Color MainColor => new("D98E2B");

    public override bool ShouldShowDisplay()
    {
        return Owner?.Character is Character.Gunslinger || Amount > 0;
    }

    public override string GetTextForAmount(int displayAmount)
    {
        int cap = ChamberManager.GetMaxAmmo(Owner);
        return $"{displayAmount}/{cap}";
    }

    public override void PrepForCombat<T>(PlayerCombatState playerCombatState)
    {
        base.PrepForCombat<T>(playerCombatState);
        ExtraCapacity = 0;
        LastSpendEmptiedCylinder = false;
        EmptiedCylinderThisTurn = false;
        BrassPeacemakerTriggeredThisTurn = false;
        ReloadedThisTurn = false;
        ReloadCountThisTurn = 0;
    }

    public override void StartOfTurnReset(PlayerCombatState playerCombatState, ICombatState combatState)
    {
        // Cylinder persists across turns; only per-turn combo flags reset.
        LastSpendEmptiedCylinder = false;
        EmptiedCylinderThisTurn = false;
        BrassPeacemakerTriggeredThisTurn = false;
        ReloadedThisTurn = false;
        ReloadCountThisTurn = 0;
    }

    public override async Task<bool> Spend<T>(ICombatState combatState, AbstractModel? spender, int amount, bool optional)
    {
        int before = Amount;
        ChamberManager.SetCardFiredLastChamber(spender, false);

        bool result = await base.Spend<T>(combatState, spender, amount, optional);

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
