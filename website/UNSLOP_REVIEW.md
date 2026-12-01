# Unslop review

Signs list: Unslop by Damir Sokolovsky, references/signs.md, CC BY 4.0, commit 620163e.

## Screens looked at

3 of 3 allowed: qa/screenshots/desktop-home.png, qa/screenshots/tablet-text-200.png, qa/screenshots/phone-text-250.png, from the first passing QA run.

## Audit, by group

- Surfaces and colour: no gradients, glows, blobs or glass. One accent (iron-gall umber) used on the primary actions, links and the marked tick on the share rail. No sign found.
- Type: headings at weight 500, sentence case labels, no tracked uppercase, tabular figures in the case table, no italic emphasis. No sign found.
- Icons: none used. No sign found.
- Spacing: 4 px steps, one padding on sibling sheets. No sign found.
- Copy: no greeting, no exclamation marks, no hype words; every number carries its denominator or setting. One fix: the question paragraph said "We asked" while the rest of the page speaks as "I"; changed to "This study asks".
- Components: one chart, one series, muted rules, accent only on the marked case. No badges or pills. No sign found.
- Landing and hero: asymmetric two-sheet split, one primary action. No sign found.
- Motion: one user-started, finite, pausable walk; hidden under reduced motion. No sign found.
- Template look: warm paper ramp and a docket world drawn from the funding line and lottery band, not a grey template. No sign found.

## Readability fixes from the enlarged-text screenshots

- 200 % tablet: the case table had a fixed minimum width, so the values column was cut at the scroll edge (0.2020 read as 0.20). Removed the minimum width so the table fits and its headers wrap.
- 250 % phone: the two case selects pushed the page 31 px wider than the viewport (found by QA). The selects now take the full width of their label.
- Reduced motion: the play button stayed visible because a display rule overrode the hidden attribute (found by QA). Added a hidden rule.

## Result

QA rerun after the fixes: 39 of 39 checks pass (qa/qa-report.json; the first failing report is in qa/history/).
