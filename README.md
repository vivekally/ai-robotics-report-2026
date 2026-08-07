# Two Robot Industries — August 2026

A physical AI field briefing. One robot industry earns billions and is almost entirely
teleoperated. The other has raised more capital in eight months than the first earns in a
year, and mostly cannot say how many units it has in the field. In the fortnight before
this was compiled, the United States closed its market to Chinese robots and China's
largest robot maker went public.

Twenty companies graded against a stated evidence bar, eleven stack layers from rare-earth
magnets to deployment, six fault lines, and the funding ledger.

## Viewing

Open [`index.html`](index.html) in any browser. It is fully self-contained — no external
fonts, scripts or assets, no network requests, no tracking. Seven tabs, deep-linkable via
URL hash (`index.html#ledger`), with a light/dark toggle in the header that follows your
system theme.

Live: <https://vivekally.github.io/ai-robotics-report-2026/>

## Contents

- **§1 Executive summary** — five findings from the fortnight that rearranged the sector,
  plus an eleven-month timeline of capital events against evidence events.
- **§2 The stack** — eleven layers, rare earths through robots-as-a-service, each with its
  players and its binding constraint. Closes with whitespace by funding tier.
- **§3 The atlas** — twenty companies grouped by the position they have taken, each card
  carrying its evidence grade and its sources.
- **§4 Fault lines** — six questions the sector cannot answer the same way twice, rendered
  as positioning spectrums, plus three ironies.
- **§5 The reality ledger** — every deployment claim graded against five stated tests, in a
  filterable table. The rubric is printed in full. Includes the programmes that did not
  survive contact.
- **§6 The money** — the funding ledger since September 2025, valuation against verifiable
  evidence, revenue on a single axis, and where China sits in the bill of materials.
- **§7 Method, conflicts & sources** — scope and exclusions, sourcing policy, an eight-entry
  conflicts log, volatility tiers, a dated watchlist, and principal sources.

## Scope

In: humanoids, mobile manipulation, warehouse and logistics automation, surgical,
agricultural and industrial robotics, and the model, simulation, component and supply-chain
layers beneath them.

Out: autonomous vehicles, defence drones, maritime and space robotics. Each is named in §7
with a one-line reason, so the omission reads as a decision rather than a gap.

## Data

`data/companies.json` and `data/rounds.json` are the single sources of truth. `build.py`
validates them, writes flat CSV exports, and injects the same data inline into `index.html`
so the page ships with no external requests.

```bash
python3 build.py
```

It is idempotent and prints what changed. Validation fails loudly if an evidence grade has
no source, a grade is unrecognised, a stack-layer reference is out of range, or a round has
an undisclosed amount with no explanatory note.

## Sourcing

Compiled 7 August 2026 against a deliberate tier-1 restriction: company filings and earnings
releases, exchange disclosures, FCC and ISO primary documents, and reporting from Bloomberg,
CNBC, TechCrunch, South China Morning Post, Nikkei, Rest of World, The Robot Report, IEEE
Spectrum, Crunchbase News, IFR, McKinsey and TrendForce.

Robotics has an unusually dense layer of search-optimised aggregator content that recycles
and inflates figures. Several widely circulated numbers could not be traced to a tier-1
source and were left out rather than repeated — a $40.7B 2025 robotics funding total, a
"$25 per operating hour" RaaS benchmark, teleoperation data costs falling from $340 to $118
an hour, and a set of precise Figure-at-BMW performance metrics. Their absence is
deliberate and is documented in §7.

## Caveats

Valuations, unit counts, shipment estimates and revenue figures are press-reported or
company-stated unless drawn from a filing, and are not independently verified. Evidence
grades, fault-line placements and whitespace assessments are editorial judgement. August is
a partial month. Where sources disagree, the conflict is recorded in §7 with the number
chosen and why, rather than smoothed.

Nothing here is investment advice. Not affiliated with, endorsed by, or published by any
company named.

## Companion reports

- [The AI Technology Stack](https://vivekally.github.io/ai-stack-report/) — where the value sits, 12 layers, 97 companies.
- [The State of the Labs](https://vivekally.github.io/ai-labs-briefing-2026/) — what 22 frontier labs believe.
- [The Frontier Board](https://vivekally.github.io/ai-frontier-tracker-2026/) — unsolved problems, 2026 funding, YC.
- [Index](https://vivekally.github.io/)
