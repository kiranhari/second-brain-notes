"""
Lecture 6 worked example — CodeAct vs. ReAct-style tool calling.

Simulates the lecture's own "cheapest country to buy a smartphone" example
(~45:25-48:36) two ways, using the SAME underlying tool functions, to isolate
and measure the lecture's claim: code-as-actions (CodeAct) reaches the correct
answer in fewer agent "turns" than one-tool-call-per-reasoning-step (ReAct /
JSON-text tool calling).

No real LLM is called -- this is a deterministic teaching simulation, matching
the pattern used in Lecture 1's and Lecture 5's worked examples. "Turns" are
counted explicitly to make the lecture's efficiency claim inspectable.
"""

from __future__ import annotations


# ---------------------------------------------------------------------------
# Shared tools (both agents call these identical functions)
# ---------------------------------------------------------------------------

# USD exchange rates and a flat tax rate per country, deliberately made up
# for this teaching example (not real-world figures).
RATES_TO_USD = {"USA": 1.00, "Japan": 0.0067, "Germany": 1.08, "India": 0.012}
TAX_RATE = {"USA": 0.08, "Japan": 0.10, "Germany": 0.19, "India": 0.18}
LOCAL_PHONE_PRICE = {"USA": 999, "Japan": 135000, "Germany": 950, "India": 85000}
SHIPPING_USD = {"USA": 0, "Japan": 15, "Germany": 12, "India": 20}


def lookup_rate(country: str) -> float:
    return RATES_TO_USD[country]


def lookup_phone_price(country: str) -> float:
    return LOCAL_PHONE_PRICE[country]


def estimate_shipping(country: str) -> float:
    return SHIPPING_USD[country]


def convert_and_tax(local_price: float, rate: float, tax: float) -> float:
    usd_price = local_price * rate
    return usd_price * (1 + tax)


COUNTRIES = ["USA", "Japan", "Germany", "India"]


# ---------------------------------------------------------------------------
# ReAct-style agent: one reasoning+tool-call "turn" per sub-step per country.
# Mirrors the lecture's description (~46:04-46:46): look up rate, look up
# price, convert+tax -- each as its own separate agent turn, for every country.
# ---------------------------------------------------------------------------

def react_agent() -> tuple[str, float, int]:
    turns = 0
    totals: dict[str, float] = {}

    for country in COUNTRIES:
        # Turn 1: reason "I should look up the exchange rate" + call tool.
        rate = lookup_rate(country)
        turns += 1

        # Turn 2: reason "now look up the local phone price" + call tool.
        local_price = lookup_phone_price(country)
        turns += 1

        # Turn 3: reason "now convert and apply tax" + call tool.
        final_price = convert_and_tax(local_price, rate, TAX_RATE[country])
        turns += 1

        # Turn 4: reason "now estimate shipping" + call tool.
        shipping = estimate_shipping(country)
        turns += 1

        totals[country] = final_price + shipping

        # Turn 5: reason "record this country's total before moving to the next".
        turns += 1

    # Final turn: reason over all totals and pick the minimum.
    cheapest = min(totals, key=lambda c: totals[c])
    turns += 1

    return cheapest, totals[cheapest], turns


# ---------------------------------------------------------------------------
# CodeAct-style agent: ONE turn writes a program that loops over every
# country, calling the same tool functions internally, then uses Python's
# own min() -- mirroring the lecture's claim (~46:55-47:42) that looping and
# selection logic can move into code instead of costing one LLM turn each.
# ---------------------------------------------------------------------------

def codeact_agent() -> tuple[str, float, int]:
    turns = 0

    # Turn 1: the agent "writes and executes" this whole program in one shot.
    def program() -> dict[str, float]:
        totals = {}
        for country in COUNTRIES:
            rate = lookup_rate(country)
            local_price = lookup_phone_price(country)
            final_price = convert_and_tax(local_price, rate, TAX_RATE[country])
            shipping = estimate_shipping(country)
            totals[country] = final_price + shipping
        return totals

    totals = program()
    turns += 1

    cheapest = min(totals, key=lambda c: totals[c])
    return cheapest, totals[cheapest], turns


def main() -> None:
    react_country, react_price, react_turns = react_agent()
    code_country, code_price, code_turns = codeact_agent()

    print("ReAct-style agent (one tool call per reasoning step):")
    print(f"  Cheapest country: {react_country}  (${react_price:.2f})")
    print(f"  Turns used:       {react_turns}")
    print()
    print("CodeAct-style agent (one program covering all countries):")
    print(f"  Cheapest country: {code_country}  (${code_price:.2f})")
    print(f"  Turns used:       {code_turns}")
    print()

    # Self-check: both agents must agree on the answer (same tools, same data) --
    # only the ACTION FORMAT differs, which is exactly the variable the
    # lecture's own CodeAct-vs-JSON/text comparison isolates.
    assert react_country == code_country, "Agents disagreed on the cheapest country!"
    assert abs(react_price - code_price) < 1e-9, "Agents disagreed on the price!"
    assert code_turns < react_turns, "CodeAct should use strictly fewer turns than ReAct here."

    savings = react_turns - code_turns
    print(f"CodeAct used {savings} fewer turns than ReAct to reach the same correct answer")
    print("-- matching the lecture's claim that code-as-actions has a higher success")
    print("   rate and accomplishes the task in fewer turns (~48:01-48:36).")


if __name__ == "__main__":
    main()
