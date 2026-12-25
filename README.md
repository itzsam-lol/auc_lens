# AuctionLens

[Satyam](https://orcid.org/0009-0004-4487-3564) · Undergraduate student, IIIT Delhi · Revised draft, December 2026

Independent work. IIIT Delhi did not contribute. No institutional endorsement is implied.

**Can the dealer–direct split tell us when the indirect bid will give a misleading estimate of foreign participation?**

At a U.S. Treasury auction the bidding channel is known before the investor breakdown. AuctionLens follows two linked questions. How much of the public sale went to foreign and international investors after the FIMA adjustment? How likely is a rolling indirect-based estimate to miss by more than five percentage points?

[Read the study](paper/main.pdf) · [Editable text](paper/paper.md) · [Run the checks](REPRODUCIBILITY.md) · [Inspect the data](DATA_AVAILABILITY.md)

## The simple benchmark was hard to beat

In a retrospective reconstruction of 288 auctions during 2022–25, 193 passed the provisional gross reconciliation screen. There were 63 large errors on that subset. Adding the nondealer share did **not demonstrate better warnings**. The shrunk maturity rate recorded the lowest Brier loss.

| Warning | Brier loss ↓ | Average precision ↑ |
|---|---:|---:|
| Shrunk term frequency | 0.213525 | 0.4043 |
| Q0 · auction and history controls | 0.217385 | 0.4306 |
| Q1 · Q0 plus nondealer share | 0.218677 | 0.4263 |
| Pooled frequency | 0.221810 | 0.3078 |

The paired gain was **−0.001292**. Its three-month 95% interval [−0.003975, +0.001011] includes zero. The six-month sensitivity [−0.003961, −0.000062] favors Q0. Four years offer limited evidence about dependence. These results establish neither equivalence nor the absence of nonlinear signal.

![Paired gain with both block widths](figures/06-intervals.svg)

Point estimates tell another cautionary story. A 12-label median achieved MAE of 3.474 percentage points, compared with 4.223 for rolling OLS. Adding the share improved exploratory ridge MAE during validation but worsened it from 3.528 to 4.140 on the historical test.

## Explore an auction offline

Download or extract this directory and open **demo/index.html** in a local browser. Keep its four files together. Filter by original term or year, read the four probabilities, and reveal the adjusted allocation. Changing the selection clears the outcome. The case shortcut shows the largest approved Q1 loss. Findings compares probability accuracy, calibration and coverage. Screenshots show historical data.

![Auction result before disclosure](docs/explorer.png)

[View the aggregate findings](docs/findings.png) · [See the mobile disclosure](docs/mobile.png)

### Why the denominator matters

A post-test diagnostic found that 32 of 66 alerts and 63 of 222 non-alerts were excluded. Only 34 alerts could be evaluated. Sixteen identified a large miss, giving 47.1% precision **among evaluated alerts only**. The 27 provisional misses among excluded alerts do not enter this calculation. Approval was unknown at issuance. The exclusion rates alone cannot quantify selection bias conditional on all predictors. Only 16 of 48 two-year auctions passed. A difference between two gross totals does not tell us which investor category is wrong.

![Fraction excluded by decision, a post-test diagnostic](figures/11-selection.svg)

## How the study works

1. Link the result to a later allotment using the security identifier and actual issue date. Keep reopenings separate. Reconcile accepted par, the Fed addition, FIMA and competitive channels.
2. Use 2010–17 for history and 2018–21 for forward validation. The primary disclosure simulation is issue plus 60 calendar days. Every other label must be available strictly before the auction day.
3. Save a 36-pair, same-term rolling OLS estimate. Only after disclosure and approval can its realized miss train the expanding warning models.
4. Hold the regularization and controls fixed. Q1 adds (direct + indirect) / competitive. Compare the same auctions by mean Q0 minus Q1 Brier loss. Resample paired sums and counts in contiguous calendar blocks, including empty months.

![Sequential estimation and disclosure](figures/02-design.svg)

The source history has 1,153 nominal coupon auctions of six original maturities. The reporting dataset retains derived values without security identifiers for the 288 test forecasts and aggregate exhibits. The 95 exclusions remain visible. The historical evaluation was completed once under a local protocol freeze. This repository contains no acquisition, fitting or test execution path.

## Reproduce the arithmetic

From the extracted root with Python 3.12, run

~~~sh
python -m pip install -r requirements.txt
python src/auctionlens/verify.py
python -m unittest discover -s tests -v
~~~

The verifier prints the independent [score summary](results/verified.json). The [reproduction guide](REPRODUCIBILITY.md) describes clean builds, dependencies and offline tests. The [evidence map](docs/evidence.md) links reported quantities to their sources.

| Location | Purpose |
|---|---|
| paper/ | LaTeX, bibliography, appendix, tables, Markdown and PDF |
| figures/ | Twelve vector panels, PNG exports and source index |
| results/ | Frozen derived inputs and arithmetic summary |
| src/ and tests/ | Independent scoring, schema and behavior checks |
| scripts/ | Rebuild figures, tables, Markdown and browser data |
| demo/ and docs/ | Static browser application, screenshots and provenance |

## Limits and citation

Simulated dates cannot establish historical first values. Conditioning on reconciliation limits generalization. The estimates do not identify owners, trading profits or a causal dealer effect. The full research context and AI assistance are disclosed in the paper. This private draft awaits final author review. It has not undergone academic peer review.

For internal reference use Satyam (2026), *When Does the Indirect Bid Mislead? Predicting Proxy Failure in U.S. Treasury Auctions Under Delayed Investor Disclosures*. AuctionLens v1.0.0, restricted draft. See [citation metadata](CITATION.cff). No project license has been granted. [Source and reuse notes](DATA_AVAILABILITY.md) distinguish official data, third-party terms and derived material.
