"""
Lecture 16 - Proactive AI Agents: the mixed-initiative interrupt-utility decision.

Implements the lecture's expected-utility comparison (Section 6, ~23:14-25:36) that
decides whether a proactive agent should fire a suggestion:

    EU(interrupt) = P_tau * B           - (1 - P_tau) * C_fp
    EU(silent)    = -P_tau * C_miss

where:
    P_tau   = model's confidence the suggestion would be useful
    B       = benefit if the suggestion is useful and accepted
    C_fp    = cost of interrupting when the suggestion was NOT wanted (false positive)
    C_miss  = cost of staying silent when the suggestion WOULD have helped

The agent should interrupt iff EU(interrupt) > EU(silent).

This is a teaching simulation (hand-set numbers from the lecture's own examples),
not a call to a real model - it exists to make the shape of the trade-off concrete.
"""

from dataclasses import dataclass


@dataclass
class Scenario:
    name: str
    p_tau: float     # confidence suggestion is useful, in [0, 1]
    benefit: float   # payoff if useful and accepted
    cost_fp: float   # cost of interrupting when not wanted
    cost_miss: float # cost of staying silent when it would have helped


def expected_utility_interrupt(s: Scenario) -> float:
    return s.p_tau * s.benefit - (1 - s.p_tau) * s.cost_fp


def expected_utility_silent(s: Scenario) -> float:
    return -s.p_tau * s.cost_miss


def decide(s: Scenario) -> str:
    eu_interrupt = expected_utility_interrupt(s)
    eu_silent = expected_utility_silent(s)
    return "INTERRUPT" if eu_interrupt > eu_silent else "STAY SILENT"


SCENARIOS = [
    # Urgent, high-value alert during focused writing (~45:23-45:34): even though the
    # user is busy, the benefit of delivering it is so high, and the cost of missing
    # it so high, that the agent should interrupt despite only moderate confidence.
    Scenario("Urgent high-value alert while user is focused writing",
             p_tau=0.6, benefit=50.0, cost_fp=3.0, cost_miss=40.0),

    # Ice-cream-discount pop-up during focused writing (~45:34-45:44): low benefit,
    # low cost of missing it, real annoyance cost -> should stay silent even at
    # moderate-to-high confidence.
    Scenario("Ice-cream discount pop-up while user is focused writing",
             p_tau=0.7, benefit=1.0, cost_fp=5.0, cost_miss=0.2),

    # GUM/GUMBO slide-help suggestion (~20:42-21:10): high confidence (knows the user's
    # real workflow), solid benefit, low interruption cost -> should interrupt.
    Scenario("Draft message to student who usually finishes slides",
             p_tau=0.8, benefit=10.0, cost_fp=1.0, cost_miss=6.0),

    # Borderline case: moderate confidence, moderate benefit, moderate costs.
    Scenario("Borderline reminder about an optional calendar conflict",
             p_tau=0.5, benefit=2.0, cost_fp=6.0, cost_miss=1.0),

    # Qwen-style false-alarm-prone suggestion: decent confidence but the benefit does
    # not outweigh a real interruption cost -> illustrates why ~50% false-alarm rates
    # persist even after fine-tuning (confidence alone is not sufficient to justify acting).
    Scenario("Moderately confident but low-value suggestion",
             p_tau=0.65, benefit=1.5, cost_fp=5.0, cost_miss=0.3),
]

EXPECTED_DECISIONS = {
    "Urgent high-value alert while user is focused writing": "INTERRUPT",
    "Ice-cream discount pop-up while user is focused writing": "STAY SILENT",
    "Draft message to student who usually finishes slides": "INTERRUPT",
    "Borderline reminder about an optional calendar conflict": "STAY SILENT",
    "Moderately confident but low-value suggestion": "STAY SILENT",
}


def run_scenarios():
    print("=== Interrupt-utility decisions for lecture scenarios ===\n")
    for s in SCENARIOS:
        eu_i = expected_utility_interrupt(s)
        eu_s = expected_utility_silent(s)
        d = decide(s)
        expected = EXPECTED_DECISIONS[s.name]
        status = "OK" if d == expected else "MISMATCH"
        print(f"[{status}] {s.name}")
        print(f"    P(tau)={s.p_tau:.2f}  B={s.benefit:.1f}  C_fp={s.cost_fp:.1f}  C_miss={s.cost_miss:.1f}")
        print(f"    EU(interrupt)={eu_i:+.2f}   EU(silent)={eu_s:+.2f}   -> {d}\n")
        assert d == expected, (
            f"Decision for '{s.name}' was {d}, expected {expected} — "
            "check the utility inputs against the lecture's own example framing."
        )


def sensitivity_sweep():
    """Show how the decision boundary shifts with confidence for a fixed scenario."""
    print("=== Sensitivity sweep: ice-cream pop-up as confidence varies ===\n")
    base = SCENARIOS[1]  # ice cream pop-up
    for p in [0.1, 0.3, 0.5, 0.7, 0.9, 0.97]:
        s = Scenario(base.name, p, base.benefit, base.cost_fp, base.cost_miss)
        eu_i = expected_utility_interrupt(s)
        eu_s = expected_utility_silent(s)
        print(f"  P(tau)={p:.2f}  EU(interrupt)={eu_i:+.2f}  EU(silent)={eu_s:+.2f}  -> {decide(s)}")
    print(
        "\nEven at very high confidence, a low-benefit / high-annoyance-cost suggestion\n"
        "can still fail to clear the bar for interrupting — confidence alone never\n"
        "justifies acting; it is one of four necessary terms."
    )


if __name__ == "__main__":
    run_scenarios()
    sensitivity_sweep()
    print("\nAll scenario assertions passed.")
