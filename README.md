# Thekedar — "Bol do, ho gaya."

A construction supply-chain agent for the **Kaya AI Grand Challenge** (Track 01 AGI, Students division).

A builder says "saman chahiye" — Thekedar does the rest: it plans the steps itself, finds the best rates, compares quotes, checks suppliers, and gives a final order list with the total cost. One job, end to end.

## The demo story

A builder is building a 2-room house. He says "saman chahiye".

1. **Material list** — what is needed, and how much.
2. **Best rates** — the best rate for each material.
3. **Compare 3 quotes** — side by side, in the same units.
4. **Supplier check** — is the supplier real and reliable?
5. **Final order list** — items, quantities, total cost.

## What it does

- **Self-check** — verifies its own numbers, cites its sources, and gives a confidence score with every answer. It never invents numbers, vendors, or sources.
- **Hindi + English** — input and output in both languages.
- **Budget guard** — stays inside the builder's budget, and says where to cut if the total goes over.
- **Quote-trap detection** — normalises units (per bag vs per tonne) and flags hidden GST and missing delivery charges.
- **Human approval** — asks "ye order kar dun?" before any order or payment. It never buys without a yes.
- **Run meter** — shows the time and cost of each run, and names the AI models used.

## Judges' requirements

- Callable as an MCP server (another agent can call it).
- Structured JSON output.
- README and easy setup (this file).
- Sources cited, confidence scores, no invented numbers.

## Team

- Satyam Patel (IIT Madras BS, Data Science) — satyampatelz
- Shivam Kumar (IIT Madras BS, Data Science)

## Status

Build window: 29 Nov – 6 Dec 2026. Round 1 submission closes Sun 6 Dec 2026 (repo + README, 5-min demo video, 8–10 slide deck).

Day 1 (29 Nov): repo created, README + design. The agent itself is built over the following days — see [DESIGN.md](DESIGN.md).

Day 2 (30 Nov): step 1 of the demo story — material list (`thekedar/material_list.py`): per-room table, 2-room house gives 5 materials (80 cement bags, 8000 bricks, 300 cu ft sand, 240 cu ft aggregate, 500 kg steel). Quantities are demo estimates; the builder confirms them before ordering. 4 tests pass.

Day 3 (1 Dec): step 2 of the demo story — best rates (`thekedar/best_rates.py`): each material gets a demo rate and a line cost (quantity × rate). 2-room house total is ₹1,49,800 (cement ₹30,400, bricks ₹56,000, sand ₹16,500, aggregate ₹14,400, steel ₹32,500). Rates are demo estimates only; real rates come from supplier quotes in step 3. 4 new tests, 8/8 pass in total.

Day 4 (2 Dec): step 3 of the demo story — compare 3 quotes (`thekedar/compare_quotes.py`): the same 2-room house list priced at 3 demo suppliers, in the same units. Cheapest is Patna Cement House at ₹1,43,000 (Sharma Traders ₹1,49,800); Bihar Building Supply is incomplete (no steel rate), so it is flagged and gets no total instead of being guessed. 4 new tests, 12/12 pass in total.

Day 5 (3 Dec): step 4 of the demo story — supplier check (`thekedar/supplier_check.py`): each of the 3 suppliers is checked on 4 things — GSTIN on the quote, at least 2 years in business, at least 80% deliveries on time, phone verified. Patna Cement House and Sharma Traders pass 4/4 ("ok"); Bihar Building Supply passes only 1/4 (no GSTIN, 1 year, 7/10 on time), so its verdict is "avoid". Supplier details are demo details only; real checks use real GST and delivery records. 4 new tests, 16/16 pass in total.

Day 6 (4 Dec): step 5 of the demo story — final order list (`thekedar/final_order.py`): the agent orders only from the cheapest supplier that passed all 4 checks — Patna Cement House, total ₹1,43,000 (cement ₹28,800, bricks ₹56,000, sand ₹15,000, aggregate ₹13,200, steel ₹30,000), saving ₹6,800 vs Sharma Traders. If no supplier passes every check, the agent orders from nobody. It always asks "ye order kar dun?" before ordering — it never buys alone. 4 new tests, 20/20 pass in total.

Day 6 evening (4 Dec): budget guard (`thekedar/budget_guard.py`): the agent checks the order total against the builder's budget; if it goes over, it says exactly where to cut — the biggest line first. Demo: total ₹1,43,000 against a ₹1,40,000 budget is ₹3,000 over, cut from bricks (biggest line, ₹56,000). 4 new tests, 24/24 pass in total.

Day 7 (5 Dec): quote-trap detection (`thekedar/quote_traps.py`): the agent normalises rates quoted in different units before comparing — ₹7,600/tonne cement = ₹380/bag, ₹60,000/tonne steel = ₹60/kg, ₹7,000/thousand bricks = ₹7/piece; an unknown unit is never guessed (returns None). It also flags hidden charges on each quote: Sharma Traders hides delivery (transport charged extra), Bihar Building Supply hides GST and delivery, Patna Cement House has no traps. The traps now show on the compared quote rows (`compare_quotes.py`). 4 new tests, 28/28 pass in total.
