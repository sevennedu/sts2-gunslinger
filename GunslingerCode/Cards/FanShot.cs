using BaseLib.Abstracts;
using MegaCrit.Sts2.Core.Models;
using Gunslinger.GunslingerCode.Mechanics;
using MegaCrit.Sts2.Core.Commands;
using MegaCrit.Sts2.Core.Entities.Cards;
using MegaCrit.Sts2.Core.GameActions.Multiplayer;
using MegaCrit.Sts2.Core.HoverTips;
using MegaCrit.Sts2.Core.Localization.DynamicVars;
using MegaCrit.Sts2.Core.Models.Powers;
using MegaCrit.Sts2.Core.ValueProps;

namespace Gunslinger.GunslingerCode.Cards;

public sealed class FanShot() : GunslingerCard(0, CardType.Attack, CardRarity.Basic, TargetType.AnyEnemy, ammoCost: 1), ITranscendenceCard
{
    public CardModel GetTranscendenceTransformedCard() => ModelDb.Card<LegendaryDraw>();

    protected override bool GlowOnLastChamber => true;

    protected override IEnumerable<DynamicVar> CanonicalVars =>
    [
        new DamageVar(4m, ValueProp.Move),
        new PowerVar<VulnerablePower>(1m)
    ];

    protected override IEnumerable<IHoverTip> ExtraHoverTips =>
    [
        GunslingerTips.Ammo,
        GunslingerTips.LastChamber,
        HoverTipFactory.FromPower<VulnerablePower>()
    ];

    protected override async Task OnPlay(PlayerChoiceContext choiceContext, CardPlay cardPlay)
    {
        ArgumentNullException.ThrowIfNull(cardPlay.Target);
        bool lastChamber = WasLastChamber;
        int hits = lastChamber ? 2 : 1;

        await DamageCmd.Attack(DynamicVars.Damage.BaseValue)
            .WithHitCount(hits)
            .FromCard(this, cardPlay)
            .Targeting(cardPlay.Target)
            .WithHitFx(lastChamber ? "vfx/vfx_heavy_blunt" : "vfx/vfx_attack_blunt", null, lastChamber ? "heavy_attack.mp3" : "blunt_attack.mp3")
            .Execute(choiceContext);

        await ChamberManager.ResolveShotOnTargetsAsync(choiceContext, Owner, this, cardPlay, [cardPlay.Target], lastChamber);

        if (lastChamber && cardPlay.Target.IsAlive)
        {
            await PowerCmd.Apply<VulnerablePower>(choiceContext, cardPlay.Target, DynamicVars.Vulnerable.BaseValue, Owner.Creature, this);
        }
    }

    protected override void OnUpgrade()
    {
        DynamicVars.Damage.UpgradeValueBy(2m);
        DynamicVars.Vulnerable.UpgradeValueBy(1m);
    }
}
