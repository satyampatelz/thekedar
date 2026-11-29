# Thekedar — Design

Final design, approved 16 Nov 2026. Build window: 29 Nov – 6 Dec 2026.

## The idea

Kaya AI is a construction supply-chain platform. Its procurement agent is called "Amber". We build a general agent for Track 01 (AGI) — an agent that takes one job from a builder and finishes it end to end, planning the steps itself.

Name: **Thekedar** — "Bol do, ho gaya." (Just say it, it's done.)

## One demo story, not separate buttons

A builder building a 2-room house says "saman chahiye". The agent plans the steps itself:

1. Material list — what is needed, and how much.
2. Best rates — the best rate for each material.
3. Compare 3 quotes — side by side, same units.
4. Supplier check — is the supplier real and reliable?
5. Final order list — items, quantities, total cost.

One job, one flow, one answer.

## Rules the agent must follow

- **Self-check.** Verify its own numbers, cite sources, give a confidence score with every answer. Never invent numbers, vendors, products, or sources.
- **Hindi + English.** The builder speaks Hindi or English; the agent answers in the same language.
- **Budget guard.** Stay inside the builder's stated budget. If the total goes over, say exactly where to cut.
- **Quote-trap detection.** Normalise units before comparing (per bag vs per tonne). Flag hidden GST and missing delivery charges.
- **Human approval.** Ask "ye order kar dun?" before any order or payment. Never buy without a yes.
- **Run meter.** Show the time and cost of each run, and name the AI models used.

## What the judges need

- MCP server — the agent is callable by another agent.
- Structured JSON output.
- README and easy setup.
- Sources cited, confidence scores, no invented numbers.

## Submission (Round 1, closes Sun 6 Dec 2026)

- Code repo + README (this repo).
- Demo video, up to 5 minutes.
- Pitch deck, 8–10 slides.
- Team names + affiliations.

Top 10 teams demo live in Mumbai on Thu 17 Dec 2026.

## Build plan

- 29 Nov — repo + README + design (this commit).
- 30 Nov – 3 Dec — the agent: material list, rate search, quote compare, supplier check, order list.
- 4 – 5 Dec — self-check, budget guard, quote traps, run meter, MCP server, JSON output.
- 6 Dec — demo video + deck + final submission.

## Team

- Satyam Patel (IIT Madras BS, Data Science) — satyampatelz
- Shivam Kumar (IIT Madras BS, Data Science)

Pending: Shivam's Devpost username (added as teammate at submission); Shivam's build role is unconfirmed.
