# Evidence and field guide

The projection in [frozen.json](../results/frozen.json) is pinned in [verify.py](../src/auctionlens/verify.py). Numbers in report tables are stored as strings to preserve the historic decimal serialization. Observation fields are numeric, Boolean or ISO dates. Every verified headline is recomputed from rows, with the exception of the full history count, which is computed in private extraction.

| Field in rows | Meaning |
|---|---|
| auction, issue, term, reopening | New York auction date, actual issue date, original years and 0/1 flag |
| max_label, last_error, errors | Latest eligible same-term label day, latest historical warning-training disclosure day and size of that error history |
| x, cp, n | 100 times indirect/public, competitive/public and nondealer/competitive. Only x uses percentage units |
| p, median, base, outside, route | Raw proxy, trailing median, ridge controls, ridge plus n and ridge plus n and r. All in percentage points |
| q0, q1, shrink, pool | Saved failure probabilities on [0,1] |
| y, release | FIMA-adjusted foreign percentage and simulated issue plus 60 days |
| approved, gap | Boolean screen result and signed workbook gross less result gross in dollars. Outcome fields for excluded events are provisional |

Competitive composition in the explorer uses indirect = (x/100)/cp, direct = n minus indirect, dealer = 1 minus n. This display calculation does not add a feature to either model.

| Report claim | Keys or formula |
|---|---|
| Eligibility and labels | rows, records and funnel. Absolute miss strictly above five and approved true for primary failures |
| Probability scores and intervals | rows, headline and risks. Recompute both widths and early cutoff with verify.py |
| Validation and selection | trials, validation, vpoint and cutoffs. Choice-conditioned numbers are descriptive |
| Shifted histories | sensitivity and shifts. Full paths have different support. Matched paths use common cases |
| Historical benchmark and point scores | point and rows. Dollar conversions, rounding stress and retained dollar summary come from point and check |
| Reliability, coverage and deferral | calibration, deferral, risks. Frozen cutoffs keep ties. Ex-post coverage is retrospective |
| Late diagnostic | Derive from rows by Q1 > cutoffs.q1 and approved. Provisional misses remain separate. Year-specific two-year counts and signed gaps were examined after the test |
| Selected loss | Maximize Q1 loss within approved rows with ties resolved by ascending original event key. The stored case key is in [example.json](../results/example.json). The paper's raw-dollar illustration was checked against the retained private source projection |

The pre-validation protocol fixed the single added term, 36-pair window, 12-release median, strict event, 60-day baseline, controls and comparison. The post-validation amendment clarified eventual approval through the frozen vintage and the early-cutoff sensitivity. Reconciliation, conditional scoring, strict prior-day availability, local one-use controls, and the preselected penalty stayed in force. Calendar blocks preserve simultaneous maturities, with January 2022 at index zero. Empty cells remain at 15, 16 and 19. See [figure sources](../figures/sources.csv) for panel-level records.

## Joining the files

Use (auction, term, issue) for each of the 288 forecasts. The rows follow auction day and original event order within day. The demo pairs its two arrays by that same row position. Its example uses all three fields because two auctions share the date.

For score ties in retrospective retention comparisons, use ascending tie_order from [event_order.csv](../results/event_order.csv) after the score. The ordinal preserves the original full event-key ordering across dates. Chronology alone need not do so. Average precision groups tied scores, and the operational policy retains ties at the cutoff. None of the ordering fields enters a fitted warning.
