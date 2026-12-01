# UI spec: where MERIT's gain over the Swiss NSF lottery comes from

## Audience and job

A reader who knows peer review or mechanism design opens the page to learn three things: what the MERIT paper set out to do, how close a reimplementation came to its Swiss NSF numbers, and what our extension found about where MERIT's worst-case gain comes from. The working part lets them pick one of the 30 evaluation sets, read its three worst-case values, compare it with a second set, and export a case note that `tools/check_export.py` accepts.

## Direction

- Product: an independent study of a grant-lottery rule, with one case docket a reader can work through.
- Character: exact, unhurried, a little archival.
- World: a funding committee's docket. Ranked proposals, a funding line, a band of proposals the committee could not separate, decided by lot. Paper, iron-gall ink, a ruled margin.
- Signature: the share rail. Each of the 30 sets is one tick on a 0 to 1 rail of the share of MERIT's gain the flattened rule keeps, with the 0.5 test line and the 95 % interval shaded like a lottery band. The rail is the one measured chart; the selected docket case is marked on it.
- What it is not: no dashboard tiles, no gradients, no badges, no icons.

## Type pairing

Cochin for headings and running text (a book face that suits a docket), Futura for labels and controls, Menlo for figures in the case table. All three are macOS system fonts; fallbacks are Georgia, Avenir Next / Helvetica and ui-monospace. Weights 400 and 500 only. Tabular figures for every number column. Sentence case labels, no tracking.

## Palette with contrast

Light: paper `#f6f3ea`, sheet `#fffdf7`, ink `#241d16`, muted ink `#5c5247`, accent iron-gall umber `#553311`, band shading `#e4d9c2`, rule `#857868`. Dark: paper `#1a1714`, sheet `#221e1a`, ink `#efe8db`, muted `#b6ab9b`, accent `#d9b48a`, band `#3a3128`, rule `#8f8373`. Every text and line pair is listed in `palette.json` and checked by `prt contrast`. The accent appears in three places only: the selected tick on the rail, the primary action, and link text.

## Spacing

4 px base, steps 4, 8, 12, 16, 24, 32, 48, 64. Reading column 40 rem; the docket section may widen to 64 rem. Sibling panels share one padding (24 px).

## Layout archetype

Funding docket split. First screen: the question, what the paper showed, our finding with its denominator, the control result, one saved case and one action ("Open the case docket"). Below: the paper half (what it set out to do, the method in plain terms, what we reproduced and how close), then our half (the extension and its result with the share rail), then the docket application, then disclosures for methods and limits, evidence, sources and licenses.

## Control states

Selects and buttons are at least 44 px tall, with a 3 px focus ring in ink. Disabled state is not used. The primary button is filled accent with paper text; the secondary button is outlined in rule colour. Hover changes the surface one step; no scale.

## Motion

One user-started, finite walk: "Step through the 30 sets" moves the rail marker set by set (30 steps, 600 ms each), can be paused, stops on a hidden tab, and under reduced motion jumps to the last set with no animation and the play control hidden.

## Copy tone

Plain statements with denominators. Each claim sits under a heading that names its own setting: paper results under the paper heading, our sparse-set results under the study heading. The exploratory gain-weighted result is labelled exploratory next to the number.

## References used

1. The Swiss NSF 2020 partial-lottery description in the paper (rank intervals and a funding line): informed the docket metaphor and the shaded band.
2. Unslop signs list (Damir Sokolovsky, CC BY 4.0): informed removing tracked uppercase labels, tile rows and multi-shade charts.
3. Edward Tufte's strip plots of individual observations: informed drawing all 30 sets as ticks instead of a bar of means.
4. Printed committee minutes with a ruled left margin: informed the margin rule and the case table.
