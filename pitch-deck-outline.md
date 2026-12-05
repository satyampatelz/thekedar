# Thekedar — Pitch Deck Outline (Kaya Round 1, 8–10 slides)

Draft outline prepared 4 Dec 2026 for Sat to approve before building the deck.
Source: DESIGN.md + README.md in this repo + Kaya mail (Round 1 closes Sun 6 Dec 2026, 11:45 PM IST).
Real numbers only — demo rates/quotes are labelled demo, never presented as real.

## Slide 1 — Title
- Thekedar — "Bol do, ho gaya."
- Kaya AI Grand Challenge, Track 01 AGI, Students division
- Team: Satyam Patel + Shivam Kumar (IIT Madras BS, Data Science)

## Slide 2 — Problem
- A builder building a house phones 5 suppliers, gets quotes in different units (per bag vs per tonne), hidden GST, missing delivery charges.
- One wrong quote = thousands of rupees lost; no time to verify each supplier.

## Slide 3 — The idea
- One job, end to end: builder says "saman chahiye", the agent plans the steps itself.
- 5 steps: material list → best rates → compare 3 quotes → supplier check → final order list.

## Slide 4 — Demo story (the 2-room house)
- Material list: 80 cement bags, 8,000 bricks, 300 cu ft sand, 240 cu ft aggregate, 500 kg steel.
- Best rates total: ₹1,49,800 (demo rates).

## Slide 5 — Quotes compared + supplier checked
- 3 quotes, same units: Patna Cement House ₹1,43,000 (cheapest), Sharma Traders ₹1,49,800, Bihar Building Supply incomplete (no steel) — flagged, no total guessed.
- Supplier check (4 checks each): Patna + Sharma 4/4 ok; Bihar Building Supply 1/4 — avoid.

## Slide 6 — Trust rules (partly built — see below)
- Self-check: verifies numbers, cites sources, confidence score; never invents numbers/vendors. — NOT built yet.
- Budget guard: stays in budget, says where to cut if over. — BUILT 4 Dec evening (`budget_guard.py`): total vs budget, biggest line named (demo: ₹1,43,000 vs ₹1,40,000 budget → ₹3,000 over, cut bricks ₹56,000).
- Quote-trap detection: unit normalisation, hidden GST / delivery flags. — BUILT 5 Dec (`quote_traps.py`): per-tonne/per-thousand rates normalised to the list's units (₹7,600/tonne cement = ₹380/bag, ₹60,000/tonne steel = ₹60/kg); traps flagged per quote — Sharma hides delivery, Bihar hides GST + delivery, Patna has none; traps show on the compared rows.
- Human approval: "ye order kar dun?" — never buys without a yes. — BUILT (`final_order.py`, 4 Dec).

## Slide 7 — How it runs (build pending — confirm before finalising)
- MCP server (callable by another agent), structured JSON output, run meter (time + cost per run, models named).
- Hindi + English, same language as the builder.

## Slide 8 — What is built (proof)
- Repo: github.com/satyampatelz/thekedar (public), README + setup.
- Steps 1–5 done 30 Nov–4 Dec, 20/20 tests pass. Budget guard added 4 Dec evening, 24/24 pass. Quote-trap detection added 5 Dec, 28/28 pass. Step 5 (final order list) = 4 Dec build.
- Demo video (up to 5 min) — Sat records in his voice; script flow = slide 4–5 story.

## Slide 9 — Why it wins / what is next
- Real problem, real money at stake; every number traceable, nothing invented.
- Next: real supplier rates via quotes, real GST/delivery records for checks.

## Slide 10 — Team + ask
- Satyam Patel (satyampatelz) + Shivam Kumar — both IIT Madras BS Data Science.
- Top 10 → live demo in Mumbai, 17 Dec 2026.

## Still missing for submission (Sat's part)
- [ ] Demo video recorded (his voice) — up to 5 min.
- [ ] Shivam's Devpost username — needed to add him as teammate.
- [ ] Deck built from this outline (approve outline first).
- [ ] Steps 5 + guards (4–5 Dec build) confirmed in repo before recording — budget guard + human approval done 4 Dec evening; quote-trap detection (GST/delivery flags) done 5 Dec; self-check/run meter/MCP/JSON still pending.
