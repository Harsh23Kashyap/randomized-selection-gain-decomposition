# Ideas

## Candidates

1. Decompose MERIT's gain over the Swiss NSF rule into an in-band part and an outside-band part, using a flattened-band rule that keeps MERIT's p outside the Swiss NSF band and replaces it by the band mean inside. Chosen.
2. Test whether strict dominance between intervals inside the Swiss NSF band drives the gain. Dropped before the seal: every band interval contains the funding line, so no band interval can lie strictly above another; the dominance share was 0 in 6 of 6 development sets.
3. Widen every band interval to the band hull and check that MERIT's gain shrinks. Dropped with idea 2: on the development slice the gain grew in 4 of 6 sets (for example 0.129 to 0.317 at density 0.75).
4. Rebuild the Manski intervals from the CC BY Swiss NSF votes (Zenodo 4531160) instead of the repository's derived file. Not done in the time box; recorded as unrun in PROTOCOL.md.
5. Compare 50 % and 90 % model intervals from the same file to see how the gap grows with interval width.

## Novelty check

Not searched (quick depth). The closest paper I already met in the reading is the source paper itself, arXiv 2506.19083v3, whose Figure 5 and Table 1 report the gain and MERIT's probability ranges on these sets but not a split of the gain by band.

## Chosen hypothesis

On the sparse Manski interval sets, most of MERIT's worst-case gain over the Swiss NSF rule comes from how MERIT splits probability inside the Swiss NSF lottery band, not from changing the outright accepts and rejects.

- Mechanism: inside the band all intervals contain the funding line, so the Swiss NSF rule's uniform split ignores how far each interval extends above or below it; MERIT can weight band members by how many top-k sets they can join. The flattened-band rule removes only that weighting.
- Measured by R, the share of the gain the flattened-band rule keeps: R = (W(flattened) - W(Swiss)) / (W(MERIT) - W(Swiss)).
- Supported if the stratified 95 % interval for mean R lies below 0.5. Refuted if it lies above 0.5. Inconclusive if it contains 0.5.
