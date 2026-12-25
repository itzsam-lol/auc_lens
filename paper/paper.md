# When Does the Indirect Bid Mislead? Predicting Proxy Failure in U.S. Treasury Auctions Under Delayed Investor Disclosures

**Satyam** · Undergraduate student, IIIT Delhi · [ORCID 0009-0004-4487-3564](https://orcid.org/0009-0004-4487-3564)

Revised draft · AuctionLens v1.0.0 · December 2026

## Abstract

An indirect award at a Treasury auction can reflect a domestic customer’s bid. Can the division of other awards between dealers and direct bidders warn when an indirect-based estimate of foreign participation will miss by more than five percentage points? We reconstruct 288 forecasts for nominal coupon auctions in 2022–2025 with simulated disclosure delays. A provisional \$500,000 gross reconciliation tolerance leaves 193 approved pairs (67.0%), including 63 large errors. Adding a linear nondealer share increases Brier loss from 0.217385 to 0.218677. The paired gain is $`-0.001292`$ (primary 95% block interval $`[-0.003975, +0.001011]`$). Six-month blocks favor the controls. A shrunk maturity rate has the lowest observed loss, 0.213525. A post-test check finds that 32 of 66 alerts lack approved outcomes. We find no demonstrated incremental benefit on the reconciled sample. The direction of a small effect and the reliability of alerts outside that sample remain unresolved.

**Keywords**  Treasury auctions, delayed labels, forecast risk, sample selection\
**JEL**  C52, C53, D44, H63

## 1. Introduction

A Treasury auction result discloses how securities were awarded across bidding channels. An analyst writing immediately afterward may want to describe foreign demand. A large indirect award makes an attractive headline because the number is already available. Yet a domestic investment fund submitting through an intermediary also contributes to that number. The subsequent investor-class report answers a different question. The analyst must decide whether an estimate is reliable enough to report before that breakdown arrives.

Choosing an estimator and monitoring an existing one are separate decisions. On approved auctions, the median of the last twelve eligible same-maturity outcomes had a mean absolute error (MAE) of 3.474 percentage points, against 4.223 for the indirect-bid regression. Even so, an analyst maintaining a historical series or checking market commentary may still need to know when to distrust the regression.

We ask one primary question. Conditional on the indirect award share, the proxy estimate, recent errors, the unusualness of the current share and auction controls, does the nondealer fraction of competitive awards improve the predicted probability of a large absolute miss? The comparison adds a single linear term to a regularized logistic model. Its appeal is that all three competitive channels appear in the result. Its weakness is that their economic interpretation can change with intermediation. Another coefficient can introduce noise even when the underlying split contains information.

### Contribution and scope

First, we link two sequential histories. Each error used for learning comes from an estimate stored before its later allocation was graded. Simulated delays govern which errors can enter subsequent warnings. Second, we compare paired probability losses against both a pooled frequency and a maturity-specific rate that borrows information across maturities. Third, we account separately for issuance, outcome approval and the evaluation of alerts. The accompanying reporting code makes these denominators and the temporal resampling calculation inspectable without estimating another model.

These choices yield an adverse result for the extra term. The primary interval includes zero, while its six-month sensitivity lies just below zero. The simple maturity benchmark outperforms both fitted warnings in observed Brier loss. A further complication emerges when the alert population is connected to the reconciliation screen. Alerts fail that screen more often than non-alerts. The paper therefore concerns performance conditional on the availability of acceptable outcomes.

## 2. Institutional background and prior evidence

### Why the two reports differ

The auction result groups competitive awards by submission route. Primary dealers bid for their own accounts, direct bidders submit for their own accounts outside that group, and indirect bids represent customers of submitting institutions. The investor-class report groups awards by type of buyer. Its foreign and international category includes private and official accounts (U.S. Department of the Treasury n.d.b; U.S. Treasury, Office of Debt Management 2019). The two classifications are margins of an unobserved cross-tabulation. A large indirect share cannot identify the foreign component of those bids. A foreign investor may also participate through another route.

Fleming (2007, Tables 5 and 6) provides the closest measurement precedent. The foreign-allotment regressions use May 2003 through December 2005 and adjust for noncompetitive foreign monetary authority awards. Table 6 reports indirect-share slopes of 0.39 and 0.65 for five- and ten-year notes, with adjusted $`R^2`$ values of 0.29 and 0.75. The difference illustrates why a single conversion factor across maturities is hard to defend. We adapt the regression to rolling windows in a later sample. We do not reproduce that study’s historical fit.

Treasury’s own comparison documents instability in the relationship (U.S. Treasury, Office of Debt Management 2019, slides 3–6). Changes in dealer shares have competing explanations, including the June 2009 reporting change and variation in risk appetite (Fleming and Myers 2013). Structural work on U.S. bills and notes distinguishes bidding strategy from willingness to pay (Hortaçsu et al. 2017). Evidence from auction bids and yields also addresses the elasticity of demand for sovereign debt (Somogyi et al. 2025). Neither the elasticity nor a bidder’s valuation can be recovered from the probability of a proxy error.

A particularly close contemporary comparison is Blossfeld and Ajakh (2026). Their working paper relates pre-auction balance sheet and funding conditions to bidder allocations and auction performance measures. Variation in the indirect and dealer shares could reflect changes in intermediation even when an analyst is interested only in foreign participation. This offers a competing explanation for movement in the covariates. Our comparison conditions on public result fields and asks whether the added share improves a warning about a later measurement. It does not test a balance sheet mechanism.

### Error prediction, abstention and data quality

Delayed evaluation of data streams distinguishes the time of prediction from the time at which the target can train a model (Grzenda et al. 2020). Predicting the loss of another model has precedents in active learning (Yoo and Kweon 2019). Selective classification studies the trade-off between error and coverage (Geifman and El-Yaniv 2017). Most closely, Inácio et al. (2026) use learned error percentiles to decide which time-series forecasts to withhold. Here the underlying quantity has already been allocated, the error boundary is absolute and the analyst cannot accelerate disclosure by issuing an alert. The warning and the point estimate are different objects.

Proper scoring rewards reliable probabilities (Gneiting and Raftery 2007). Calibration asks whether event frequencies agree with stated probabilities (Guo et al. 2017), while paired forecast comparisons account for shared outcomes and temporal dependence (Diebold and Mariano 1995). We use calendar resampling of paired losses. We make no algorithmic priority claim for these ingredients.

An outcome-quality filter can change the population described by a regression. Selection theory motivates care about such conditioning (Heckman 1977). In finance, missing delisting returns provide a concrete example of how coverage can matter (Shumway 1997). That example supplies no evidence about the cause of an auction discrepancy. We lack an exclusion restriction or other independent source of truth that would justify correcting a selected label. We instead describe which observations survive and keep provisional values separate.

## 3. Data and measurement

### Unit of observation and accounting

An event is a security identifier, auction date and actual issue date. Reopenings can repeat the identifier. We join the investor table by identifier and issue date, verify maturity and security family, and check the earlier original issue for each reopening. The data come from the archived Fiscal Data auction results and the Treasury coupon investor-class workbook (Bureau of the Fiscal Service n.d.; U.S. Department of the Treasury n.d.a). Each amount below is accepted par in U.S. dollars. Workbook amounts reported in billions are converted to dollars before reconciliation.

Let $`T`$ be total accepted awards, $`S`$ the Federal Reserve’s System Open Market Account (SOMA) addition and $`P`$ the public accepted subtotal. Within competitive awards $`C`$, write $`D`$ for primary dealers, $`A`$ for direct bidders and $`I`$ for indirect bidders. Let $`F`$ be the separately reported noncompetitive award to Foreign and International Monetary Authorities (FIMA) and $`N`$ the other noncompetitive awards. The verified identities are
``` math
C=D+A+I,\qquad P=T-S=C+N+F,\qquad 0<C\leq P. \tag{1}
```
The later foreign and international allotment $`G`$ includes the FIMA component under Treasury’s classification (U.S. Treasury, Office of Debt Management 2019, slide 3). The early input $`x`$ and adjusted target $`y`$, in percentage points of public awards, are
``` math
x=100\,I/P,\qquad y=100\,(G-F)/P . \tag{2}
```
Subtracting all noncompetitive awards would remove unrelated amounts. Including SOMA in the denominator would change the economic question. Neither share identifies residence by individual order, country or ultimate beneficial ownership.

The additional variable $`n`$ is a fraction, as is the secondary route variable $`r`$,
``` math
n=(A+I)/C=1-D/C,\qquad r=I/(A+I),\qquad I/C=(x/100)/(C/P). \tag{3}
```
Where $`r`$ exists, $`nr=I/C`$. Holding $`x`$ and $`C/P`$ fixed, a higher $`n`$ implies a larger direct share and a smaller dealer share. These two control inputs determine $`I/C`$ algebraically. A logit linear in the inputs does not explicitly receive their ratio and in general cannot express that ratio as a linear combination. Equation 3 thus motivates a restricted incremental test. It cannot isolate a causal dealer effect.

### Construction and attrition

We use nominal fixed-rate notes and bonds with original terms of two, three, five, seven, ten or thirty years. The historical file contains 1,153 events from 2010 through 2025. The 2022–2025 result capture had 1,696 entries. Removing 1,360 outside the instrument definition and 48 of other terms leaves 288 results, with 222 original issues and 66 reopenings. Two auctions marketed as five-year notes in January 2022 and February 2025 reopened seven-year originals. This explains the unequal issued counts for those two terms. Each selected result linked uniquely to a disclosure. We did not establish reverse coverage of every row of the source workbook.

![Figure 1](../figures/03-sample.png)

*Figure 1. Auction counts by stage. The right-hand column separates approved forecasts from their subset of large errors.*

Approval requires a complete class sum equal to workbook gross, exact SOMA agreement, $`0\leq y\leq100`$ and the dollar screen below.
``` math
\lvert\mbox{workbook gross}-T\rvert \leq \$500{,}000,
  \qquad T=\mbox{auction total accepted}.
```
Exact gross matches alone could not support a full estimation window in development. We kept the provisional tolerance of half a display increment so that training and scoring would use the same rule. We have no measurement-error justification for this cutoff or evidence that it bounds error in $`G`$. All 95 exclusions arose solely from that gross criterion. An approval therefore means that accounting checks passed. It does not certify the underlying allocation. Figure 1 separates forecasts issued from observations scored.

## 4. Information and temporal design

### A reconstruction with two clocks

For each New York auction day we admit the event’s own archived result and otherwise use information through the preceding day. No closing yield on the auction day enters. Coupon investor-class reporting normally occurs twice a month (U.S. Department of the Treasury n.d.c). The schedule establishes neither the exact first release of each row nor the value first reported. We use the captured December 7, 2026 workbook as the scoring vintage. The main simulation assigns disclosure to issue date plus 60 calendar days. That delay is a scenario, not an estimate of normal publication latency.

Write $`t_i`$ and $`s_i`$ for auction and simulated release dates and $`a_i`$ for later approval. For an auction $`t`$ (also denoting its date), the eligible history is
``` math
\mathcal{H}_t=\{i:\ t_i<t,\ s_i<t,\ a_i=1\}. \tag{4}
```
Same-day auctions share one history. Disclosures dated today are ineligible. We store each forecast before consulting its disclosure. Reconciliation affects future histories through 4, never current issuance. Figure 2 shows a saved event with simulated release dates.

![Figure 2](../figures/01-timeline.png)

*Figure 2. Two-year auction on November 21, 2022. The first two dates are the latest eligible releases in each history. Only after the final date can the graded error enter training.*

### Model choice and the local freeze

Construction and warm-up used 2010–2017. Chronological validation used 2018–2021 with updates after release. Among 289 validation forecasts, 12 outcomes were pending at the January 1, 2022 cutoff and 38 other cases failed the screen. Only the 239 approved outcomes released strictly before that date informed selection. Three December 2018 examples had been inspected for source reconciliation. Removing those dates from validation scoring leaves 238 eligible pairs and a gain of $`-0.000416`$, compared with $`-0.000371`$ on 239. Pending outcomes could enter future fits only after becoming eligible. They could not change settings.

A local protocol specified the hypothesis and selection rule before validation. After observing validation, but before test access, an amendment clarified eventual approved outcomes through the pinned vintage, the separate early cutoff, source binding, parent checks and one-use controls. It retained the original validation forecasts, penalty and alert thresholds. This was a local freeze without public preregistration. The historical test was run once and is permanently consumed. Recomputing saved losses does not create new validation evidence.

Cohorts use auction dates even when settlement or disclosure falls in another year. Of the 288 test forecasts, 276 had simulated release before 2026. Of those, 185 passed. The other twelve releases contributed eight approved pairs within the vintage. After the final auction, disclosures affected scoring only. No 2026 auction entered the study.

## 5. Methodology and hypothesis

### The first-stage proxy

Let $`W_t`$ contain the most recent 36 eligible observations of the same original maturity in auction order. We require a full window. With an intercept, ordinary least squares (OLS) gives
``` math
(\hat\alpha_t,\hat\beta_t)=\arg\min_{\alpha,\beta}\sum_{i\in W_t}(y_i-\alpha-\beta x_i)^2,
 \qquad p_t=\hat\alpha_t+\hat\beta_t x_t . \tag{5}
```
For constant $`x`$ we use the training mean of $`y`$. We never clip the primary estimate. The benchmark is the median of the last twelve eligible same-term outcomes.

At disclosure we compute the absolute error and the indicator for a large miss,
``` math
e_t=|p_t-y_t|,\qquad z_t=\mathbf{1}\{e_t>5\}. \tag{6}
```
Exactly five percentage points is a non-event. The rule uses stored precision. For a \$40 billion public sale, five points correspond to a \$2 billion difference in estimated allocations. This scale illustration does not specify a cost to investors.

![Figure 3](../figures/02-design.png)

*Figure 3. Sequential estimation and grading. The disclosure stage follows persistence of the forecast. Later models can learn from previously issued errors only.*

### The warning models

An analyst wants the probability of a large miss given the information $`\mathcal I_t`$ available at the auction result. We issue a warning probability for every test auction. Training uses earlier forecast errors only after disclosure and approval. The primary evaluation likewise covers only auctions that later pass reconciliation. For this population the conditional probability is
``` math
\Pr(z_t=1\mid\mathcal I_t,\,a_t=1).
```
The approval indicator $`a_t`$ from equation 4 is unknown at issuance and never enters the current predictors. Extending the interpretation to all issued warnings requires assumptions about excluded outcomes. Figure 3 shows how storing each forecast before disclosure prevents later estimates from replacing the original prediction.

Q0 uses maturity indicators, reopening, $`x`$, $`C/P`$, $`p_t`$, unusualness of $`x`$ in its window, a constant-window flag, recent error magnitude and failure frequency, bid-to-cover and the high-to-median yield spread. Q1 adds only $`n`$. Both are expanding pooled logistic regressions with identical rows, training-only transformations and a shared penalty. Let $`u_t`$ contain only the transformed Q0 controls and let $`\widetilde n_t`$ denote $`n_t`$ standardized using that fit’s training rows. Define the column vectors $`v_{0t}=u_t`$ and $`v_{1t}=(u_t^\top,\widetilde n_t)^\top`$. The fitted probabilities satisfy
``` math
\operatorname{logit}(q_{jt})=b_j+v_{jt}^\top\theta_j,\qquad j\in\{0,1\}. \tag{7}
```
At each update we estimate both models separately. The comparison concerns predictive performance, without a coefficient test.

We require 60 eligible past errors. If either class has fewer than 20 cases, both models use the pooled frequency. No test forecast required that fallback. Appendix A specifies preprocessing and numerical choices.

The pooled reference is the historical failure fraction $`\bar z_t`$. If maturity $`m`$ has $`K_{mt}`$ failures among $`L_{mt}`$ eligible errors, its shrunk estimate is
``` math
q^{S}_{mt}=\frac{K_{mt}+20\bar z_t}{L_{mt}+20}. \tag{8}
```
This benchmark permits differences in failure rates without estimating the full set of covariate effects. Both references use the same information restrictions as the fitted warnings.

### Statistical inference

The primary hypothesis is that adding $`n`$ reduces expected Brier loss on paired operational forecasts with approved outcomes. Define the signed gain on that set $`\mathcal A`$ as
``` math
d_t=(q_{0t}-z_t)^2-(q_{1t}-z_t)^2,\qquad
 \widehat\Delta=\frac{1}{|\mathcal A|}\sum_{t\in\mathcal A}d_t . \tag{9}
```
A positive value favors Q1. For a binary event with conditional probability $`\pi=\Pr(z_t=1\mid\mathcal I_t,a_t=1)`$, expected squared loss is $`\pi(1-\pi)+(q-\pi)^2`$. The loss rewards probability accuracy, whereas a ranking can remain unchanged under a monotone distortion. The statistic weights each approved auction equally.

We resample paired monthly loss sums and counts using contiguous overlapping blocks (Künsch 1989). The primary width is three calendar months, with six as a sensitivity. We retain empty months and all maturities in each selected month. For each width we take two-sided 95% percentile limits from 10,000 draws. Appendix B gives the algorithm. The paths remain fixed. The procedure relies on tolerably stable temporal dependence over a short span. It omits some refitting and selection uncertainty.

Only equation 9 on the primary sample with three-month blocks has confirmatory status. A crossing of zero leaves superiority unresolved. No equivalence margin or minimum economically worthwhile gain was specified. All subgroup, point, ranking and policy results are descriptive.

## 6. Empirical results

### Which auctions contribute?

Table 1 reports both the denominator at issuance and the approved population. The 193 approved outcomes include 63 large errors (32.6%). The 95 exclusions have 42 provisional misses (44.2%) if the recorded values are taken at face value. These are separate counts. A difference in total awards cannot tell us whether the foreign allocation is wrong.

**Table 1**

| Group    | Issued | Excluded | Approved | Failures |          Gain |
|:---------|-------:|---------:|---------:|---------:|--------------:|
| 2022     |     72 |       17 |       55 |       15 | $`-0.001529`$ |
| 2023     |     72 |       36 |       36 |       11 | $`-0.001281`$ |
| 2024     |     72 |       27 |       45 |       19 | $`-0.001599`$ |
| 2025     |     72 |       15 |       57 |       18 | $`-0.000829`$ |
| 2 years  |     48 |       32 |       16 |       10 |  $`0.000866`$ |
| 3 years  |     48 |        7 |       41 |       16 | $`-0.002150`$ |
| 5 years  |     46 |       10 |       36 |        8 | $`-0.000998`$ |
| 7 years  |     50 |        7 |       43 |       13 | $`-0.002669`$ |
| 10 years |     48 |       19 |       29 |       13 | $`-0.000886`$ |
| 30 years |     48 |       20 |       28 |        3 |  $`0.000045`$ |

Attrition and descriptive paired Brier gains by year and original maturity. A positive gain favors Q1.

![Figure 4](../figures/04-coverage.png)

*Figure 4. Approved observations by auction month. April, May and August 2023 contribute zero observations but remain in the inference calendar.*

The gain was negative in every year. New issues contributed 148 pairs with gain $`-0.001386`$ and reopenings 45 with gain $`-0.000984`$. The signs differ across original terms. Equal weighting of the six term-specific gains gives $`-0.000965`$. This changes the contribution of sparse terms, particularly two-year notes. Figure 4 also shows how calendar coverage changed. There are 45 occupied months in the four-year period.

### Incremental information and the simple benchmark

Table 2 separates rankings from probability accuracy. The two logits have lower realized loss than the pooled baseline. Neither achieves the loss of the shrunk term rate. The pooled comparator alone would give an incomplete view of practical usefulness. The shrunk rate may trade a smaller estimation burden for lower flexibility. Its ranking is consistent with that explanation but does not establish why it won.

**Table 2**

| Warning          |        Brier | Skill (%) | Mean risk (%) |         AP |
|:-----------------|-------------:|----------:|--------------:|-----------:|
| Q0 controls      | $`0.217385`$ |   $`2.0`$ |      $`27.2`$ | $`0.4306`$ |
| Q1 plus $`n`$    | $`0.218677`$ |   $`1.4`$ |      $`26.2`$ | $`0.4263`$ |
| Shrunk term rate | $`0.213525`$ |   $`3.7`$ |      $`28.5`$ | $`0.4043`$ |
| Pooled rate      | $`0.221810`$ |   $`0.0`$ |      $`28.6`$ | $`0.3078`$ |

Probability forecasts on approved auctions. Skill uses pooled Brier loss as the denominator. AP denotes average precision.

![Figure 5](../figures/05-loss.png)

*Figure 5. Mean squared probability losses on 193 pairs. A narrow horizontal scale displays differences between the four fixed forecasts.*

The point estimate of Q0 loss less Q1 loss is $`-0.001292`$. Relative to the fitted control, the extra term moved the observed loss in the unfavorable direction. Table 3 and Figure 6 show why we stop short of a stronger claim. Under the primary block width the data allow a modest benefit or deterioration. Under the longer blocks the upper limit is slightly negative. Choosing that interval after seeing the outcomes would change the standard of evidence.

**Table 3**

| Sample | Pairs | Failures | Gain | 3 months | 6 months |
|:---|---:|---:|---:|---:|---:|
| Main | 193 | 63 | $`-0.001292`$ | \[$`-0.003975`$, $`0.001011`$\] | \[$`-0.003961`$, $`-0.000062`$\] |
| Early | 185 | 61 | $`-0.001315`$ | \[$`-0.004036`$, $`0.001085`$\] | \[$`-0.003980`$, $`-0.000035`$\] |

Paired Brier gain and conditional 95% limits. The early cutoff uses simulated releases strictly before 2026.

![Figure 6](../figures/06-intervals.png)

*Figure 6. Paired gain on approved outcomes. The vertical line marks equal observed loss. Both intervals condition on the same saved paths.*

### Calibration and ranking

Both logits’ average precision exceeded the observed failure rate of 0.3264. Q0 has an average precision of 0.4306 and Q1 has 0.4263, while the shrunk rate has 0.4043. This ordering differs from Brier loss (Figure 5). An analyst allocating a fixed probability to a large miss needs more than a useful ordering.

The mean Q1 probability of 26.2% understates the approved failure frequency by roughly 6.4 percentage points. Of 54 predictions below 20%, fourteen failed. In the next bin, the mean forecast was 27.7% and the observed rate was 34.4% across 125 observations. Only twelve forecasts were in the 40–60% bin. Two were in the 60–80% bin, both failures. None were higher. A degenerate 100% resampling interval on two observations gives no useful measure of precision. Figure 7 deliberately shows this isolated point.

![Figure 7](../figures/07-calibration.png)

*Figure 7. Q1 reliability by fixed probability bin. The diagonal indicates agreement. Vertical bars are three-month block limits for observed frequencies.*

### Deferral and economic interpretation

Each warning policy uses its validation 80th percentile as a frozen cutoff and retains ties. On approved forecasts, Q1 identified sixteen large errors with 34 alerts. This amounts to 8.29 correct alerts per 100 approved forecasts and recall of 25.4%. The analyst would still retain 47 large misses among 159 estimates. The retained set as a whole has MAE of 3.742 points and a mean absolute allocation difference of \$1.708 billion. The dollar conversion uses each auction’s public subtotal. It is an allocation discrepancy, with no security price change or trading payoff attached.

**Table 4**

| Rule             | Alerts | Hits | Kept (%) |  MAE (pp) | Failures (%) |
|:-----------------|-------:|-----:|---------:|----------:|-------------:|
| Q0 controls      |     31 |   14 | $`83.9`$ | $`3.816`$ |     $`30.2`$ |
| Q1 plus $`n`$    |     34 |   16 | $`82.4`$ | $`3.742`$ |     $`29.6`$ |
| Shrunk term rate |     29 |   13 | $`85.0`$ | $`3.918`$ |     $`30.5`$ |

Fixed decision rules on approved auctions. Coverage, OLS MAE and failure frequency describe retained estimates. Hits are alerted failures.

![Figure 8](../figures/08-retention.png)

*Figure 8. Ex-post coverage comparison on approved estimates. The dashed line gives the expectation under random deferral. Future ranks are unavailable at the auction.*

The operational rules in Table 4 retain different numbers. Figure 8 instead holds coverage approximately fixed by ranking the entire set retrospectively. At 154 retained estimates, the descriptive MAEs are 3.808 points for Q0, 3.745 for Q1 and 3.884 for shrinkage. These comparisons condition on realized eligibility. They cannot price the cost of silence. A policy that avoids some large errors could still leave a briefing without an estimate when demand is most interesting.

### Exploratory point estimates

Table 5 concerns $`y`$ itself. The 12-label median has the lowest observed MAE. OLS has a positive mean signed error of 2.822 points. A difference between mean bias and mean absolute error is expected because some misses are negative. Clipping OLS to the feasible range changes no approved estimate.

**Table 5**

| Estimate           |       MAE |      Bias |    USD bn | $`>3`$ | $`>5`$ | $`>7.5`$ |
|:-------------------|----------:|----------:|----------:|-------:|-------:|---------:|
| Trailing median    | $`3.474`$ | $`0.576`$ | $`1.552`$ |     86 |     47 |       22 |
| Rolling OLS        | $`4.223`$ | $`2.822`$ | $`1.932`$ |    114 |     63 |       26 |
| Ridge controls     | $`3.528`$ | $`1.485`$ | $`1.623`$ |    101 |     52 |       11 |
| Ridge plus $`n`$   | $`4.140`$ | $`2.873`$ | $`1.898`$ |    116 |     65 |       26 |
| Ridge plus $`n,r`$ | $`4.212`$ | $`2.979`$ | $`1.929`$ |    118 |     68 |       26 |
| Clipped OLS        | $`4.223`$ | $`2.822`$ | $`1.932`$ |    114 |     63 |       26 |

Exploratory estimates. MAE and signed bias are in percentage points. Dollars are mean absolute differences in billions. The last columns count absolute misses above each threshold.

![Figure 9](../figures/09-reversal.png)

*Figure 9. Exploratory point models on 239 operational validation pairs and 193 historical test pairs. The lines connect the two summaries for each specification.*

Adding $`n`$ to ridge lowered validation MAE from 3.497 to 3.372 points. On the locked test it raised MAE from 3.528 to 4.140 (Figure 9). Adding $`r`$ raised it further.

Validation informed model choice and cannot supply independent confirmation of a selected comparison. The primary comparison still concerns the risk of the event in equation 6.

### A large error with a low warning

To make a failure reproducible we select the largest approved Q1 loss, breaking ties by ascending event key. The two-year note auctioned on November 21, 2022 had an indirect award of \$23,321,067,500 on public awards of \$42,000,092,800. This gives $`x=55.5262\%`$. The rolling regression estimated 19.8678%. The two warning probabilities were 9.63% and 7.99%, both below their cutoffs. The latest eligible pooled error was dated November 14 and 553 errors were available.

The issue date was November 30. At simulated release on January 29, 2023, the recorded foreign category of \$5.3009 billion less \$100 million FIMA implied $`y=12.3831\%`$. The positive miss of 7.4848 points gave Q1 loss 0.8466. Figure 10 shows the discrepancy. Selection on loss makes this an extreme illustration. Its purpose is to show a missed warning, without estimating how frequently this particular combination occurs.

![Figure 10](../figures/12-failure.png)

*Figure 10. Largest approved Q1 loss. The shaded region extends five percentage points on either side of the proxy. The adjusted allocation lies below that band.*

## 7. Prespecified robustness analyses

The early cutoff in Table 3 grades only the 185 approved outcomes simulated to arrive before 2026. Its 61 failures yield a similar paired gain. This comparison removes late disclosures from scoring without changing earlier forecasts. The other scenarios alter parts of the information set or measurement rule. Each had a separate sequential history in the original evaluation.

**Table 6**

| Path               | Pairs | Failures |          Gain | OLS | Risk | Flips |
|:-------------------|------:|---------:|--------------:|----:|-----:|------:|
| 60 days            |   193 |       63 | $`-0.001292`$ |   0 |    0 |     0 |
| 45 days            |   193 |       63 | $`-0.001251`$ | 135 |  193 |     2 |
| 90 days            |   193 |       67 | $`-0.001923`$ | 152 |  193 |     6 |
| 15 days            |   193 |       61 | $`-0.001357`$ | 171 |  193 |     6 |
| Issue day          |   193 |       61 | $`-0.001287`$ | 171 |  193 |     6 |
| Competitive shares |   193 |       63 | $`-0.001504`$ |   0 |    0 |     0 |
| Marketed term      |   193 |       67 | $`-0.001995`$ | 117 |  193 |     4 |
| No gross limit     |   288 |       91 | $`-0.000919`$ | 191 |  193 |    21 |

Prespecified paths. Last three columns count changed OLS histories, changed warning histories and changed failure labels on the original approved set.

The 45- and 90-day alternatives change many training windows (Table 6). The shorter 15-day path is motivated by the schedule, and the issue-day path is deliberately optimistic. Counts of changed memberships happen to coincide for the two shorter cases. They do not establish actual reporting times. The competitive-denominator path uses $`C`$ in place of $`P`$ for both shares. It changes values even when window membership stays fixed. A marketed-term alternative changes the grouping of the atypical reopenings.

Removing the gross limit changes both training and eligibility. On the broader 288 observations that alternative records 91 failures. On the original 193 its gain is $`-0.001038`$ with 60 failures. A distinct descriptive calculation holds the primary forecasts fixed and adds provisional scores. It yields 105 misses among 288 and gain $`-0.002195`$. The difference between these counts reflects how the rolling proxy itself changes with training eligibility. Neither calculation certifies the excluded disclosures.

All eight complete paths give negative gains with three-month intervals containing zero. Their extensive overlap precludes counting them as independent replications. Alternative boundaries of three and 7.5 points describe miss sizes in Table 5. They do not redefine the primary event.

## 8. Post-test diagnostics of selection

After the historical test, a descriptive check on December 23, 2026 cross-tabulated stored Q1 alerts against approval. The additional examination of two-year composition and the direction of gross gaps also followed the test. No observation, prediction, cutoff or inferential comparison changed.

**Table 7**

| Decision | Issued | Approved | Excluded | Approved misses | Provisional misses |
|:---------|-------:|---------:|---------:|----------------:|-------------------:|
| Alert    |     66 |       34 |       32 |              16 |                 27 |
| No alert |    222 |      159 |       63 |              47 |                 15 |

Post-test diagnostic of Q1 decisions. Approved misses count large errors on reconciled auctions. Provisional misses count apparent large errors among exclusions and do not enter primary scores.

![Figure 11](../figures/11-selection.png)

*Figure 11. Post-test diagnostic of evaluation coverage. Each denominator is the number of issued decisions in its group, including excluded outcomes.*

Table 7 and Figure 11 reveal a problem for interpretation at issuance. The gross screen excluded 48.5% of alerts versus 28.4% of non-alerts. Among the 34 evaluated alerts, sixteen identified large misses. The resulting 47.1% precision is conditional. The 27 provisional misses among excluded alerts do not enter the numerator or denominator. We cannot infer precision for all 66 alerts. The difference in exclusion rates raises a concern about generalization, but it does not measure selection bias conditional on the full set of predictors.

![Figure 12](../figures/10-maturity.png)

*Figure 12. Descriptive reconciliation exclusions by original term. Fractions give the number excluded over all forecasts issued for each term.*

Only sixteen of 48 two-year auctions passed (Figure 12). The annual approved counts were five, two, two and seven. In 81 of the 95 exclusions the workbook gross was below the result gross. The largest signed gap by magnitude was $`-\$149{,}593{,}400`$ for the two-year auction of July 24, 2023, issued July 31. We cannot attribute that difference to a particular investor category. The diagnostic identifies variation in the ability to grade a warning. It leaves the mechanism of missingness unresolved.

## 9. Limitations and conclusion

Four limitations constrain interpretation. First, the target is a reported investor category adjusted for FIMA, with no allocation of individual orders to bidding routes. Second, the dataset approximates information availability. A delay imposed on revised values cannot reconstruct first-publication values. Third, a later gross screen removes one third of issued forecasts and nearly half of alerts. Neither the direction of a total discrepancy nor a broader sensitivity recovers the true conditional distribution among those excluded. Fourth, estimation occurs across changing regimes with few independent stretches of calendar time. Calendar blocks preserve some dependence while leaving model-choice uncertainty outside the interval.

On the approved historical auctions the added nondealer share did not demonstrate better failure probabilities. A shrunk term frequency achieved the lowest observed loss and the median had lower point error than the monitored proxy. A reader choosing an estimator should take both benchmarks seriously. A reader monitoring the indirect proxy should also ask which alerts can be assessed. A conclusion about equivalence, the absence of nonlinear information or profitability would go beyond this comparison.

Future confirmation requires independently reserved observations. Capturing both releases as they first appear, recording subsequent revisions and reconciling discrepancies against independent records would help separate proxy failure from reporting differences. The historical period cannot serve again as fresh evidence.

## Data availability

No public download is available. The restricted file `results/frozen.json` contains derived shares, forecasts, reconciliation flags and outcomes for the 288 test auctions. Auction date, original term and issue date identify events within this file. Security identifiers and raw sources are omitted. Dates can still identify auctions. The companion preserves original tie order in `results/event_order.csv`. The private research archive remains unavailable. The source links and digests in `DATA_AVAILABILITY.md` describe the captured files. Current downloads may differ.

## Code availability

Within the restricted AuctionLens v1.0.0 companion, `src/auctionlens/verify.py` recomputes losses and intervals from saved predictions. The table and figure scripts in `scripts/` rebuild exhibits from these records and stored summaries. The offline explorer opens at `demo/index.html`. The companion cannot refit models or repeat the historical evaluation. Public distribution and licensing remain undecided.

## Author affiliation

Satyam is an undergraduate student at IIIT Delhi. The work was conducted independently. IIIT Delhi did not contribute to it. No institutional endorsement is implied.

## AI assistance

OpenAI Codex assisted with source discovery, software development, analysis, arithmetic checks, manuscript drafting, editing, graphics and demonstration design. The internal assessment also involved AI assistance. It does not constitute academic peer review. This draft awaits Satyam’s final review and acceptance of responsibility before circulation.

## Appendix A. Estimation details

### Predictors and transformation

Let $`\bar x_W`$ and $`\sigma_W`$ be the training mean and population standard deviation of the 36 indirect shares. Unusualness is $`|x_t-\bar x_W|/\sigma_W`$ when the deviation is positive, otherwise zero with a separate indicator. Recent absolute error and recent failure frequency average the latest twelve eligible same-term errors, using all available if fewer exist. The historical set includes proxy errors saved before the warning model reached its own training minimum.

The contemporaneous bid-to-cover ratio is taken from the published result. When both yields are in percentage units, the yield dispersion in basis points is
``` math
\mathrm{spread}_{\mathrm{bp}}=100\times(\mathrm{high\ yield}-\mathrm{median\ yield}). \tag{10}
```
Neither a yield measured at the close nor a later investor-class observation enters that result’s predictor vector. Missing controls use past medians, or zero if the field has no past observation, with missingness indicators. Within each fit, continuous columns are centered at training means and divided by training population standard deviations. A standard deviation at most $`10^{-12}`$ uses a unit divisor. Term, reopening, missingness and constant-window indicators remain unscaled.

### Regularization and validation

For model $`j`$ in equation 7, transform every training row $`i`$ using the same fit’s scaling parameters. Write $`\eta_{ji}=b_j+v_{ji}^{\top}\theta_j`$. Minimize over $`b_j`$ and $`\theta_j`$ the objective
``` math
\sum_i \big[\log(1+\exp(\eta_{ji}))-z_i\eta_{ji}\big]+\frac{\|\theta_j\|_2^2}{2\kappa}. \tag{11}
```
Equation 11 penalizes every slope, including the single extra slope on $`\widetilde n_i`$ in Q1. The intercept is unpenalized. Newton iterations fit the original models. Using $`\kappa`$ for the inverse penalty avoids confusing it with competitive awards $`C`$. The selection rule takes the lowest validation Q0 Brier score and favors the smaller inverse penalty in a tie. Both models use $`\kappa=0.1`$ on every subsequent path.

**Table 8**

| Inverse penalty | Pairs |     Q0 Brier |     Q1 Brier |
|:----------------|------:|-------------:|-------------:|
| 0.01            |   239 | $`0.183786`$ | $`0.183878`$ |
| 0.1             |   239 | $`0.180390`$ | $`0.180761`$ |
| 1.0             |   239 | $`0.182774`$ | $`0.185611`$ |

Chronological validation on released pairs. The shared inverse penalty minimized Q0 loss.

We selected the shared penalty using Q0 validation loss. The comparison therefore measures the contribution of the extra term at that setting and does not compare separately optimized models.

The validation comparison in Table 8 pools operational observations. The fixed Q0, Q1 and shrunk cutoffs are 0.344389153065, 0.331720757327 and 0.382781035422 respectively. Linear interpolation of each validation 80th percentile defines these cutoffs. Only a strictly larger score triggers deferral. The descriptive ex-post curve retains rounded target counts after sorting risk with ascending event key for ties. Average precision accumulates precision weighted by successive recall increments with tied scores grouped. Brier skill is one minus mean loss divided by mean pooled-reference loss.

### Point estimates and units

The exploratory ridge minimizes a sum of squared errors plus ten times the squared slope norm with free intercept. Its response is $`y`$ on released historical error records. Restricted inputs are maturity, reopening, $`C/P`$, log public dollars, bid-to-cover, yield spread and the trailing median. The nested specifications add $`n`$, then $`r`$. If $`A+I=0`$, $`r`$ uses the past-only missing-value rule. The restricted design omits $`x`$, individual bid shares and the OLS prediction. Signed bias averages estimate less outcome. Mean absolute allocation error averages the absolute percentage-point error multiplied by $`P/100`$ at each sale.

Threshold calculations use twelve-decimal stored precision. A grid stress propagates \$50 through the absolute OLS prediction weights and current outcome conversion. It found no ambiguous five-point classification among approved rows. The closest absolute distance to five was 0.03794 points. Grid precision does not address revisions or systematic measurement error.

## Appendix B. Calendar inference and evidence boundary

For each calendar month $`m`$ from January 2022 through December 2025, store paired sum $`U_m`$ and count $`V_m`$. An empty month contributes $`(0,0)`$. For width $`b`$ form all $`49-b`$ overlapping noncircular blocks. Draw $`48/b`$ starts independently with replacement, retaining the paired month totals. The replicate statistic for sampled month indices $`M^*`$, including repetitions, is
``` math
\widehat\Delta^*=\frac{\sum_{m\in M^*}U_m}{\sum_{m\in M^*}V_m}. \tag{12}
```
Truncate to 48 months and redraw any zero-denominator sample. Both widths divide 48 exactly. Reset the NumPy default random generator to seed 41207 for each width. Use linear interpolation for the 2.5th and 97.5th percentiles of 10,000 valid replicates. Monthly counts matter because averaging monthly means would change the estimand. The calendar spans only sixteen disjoint lengths of three months and eight of six. Dependence across those lengths can persist.

The private evidence record binds input and output streams to the completed local run. It cannot establish who controlled the machine, exclude activity elsewhere or verify the first values historically available to participants. Reproduction checks compare saved inputs, predictions and scores. The reporting edition recomputes losses and intervals from saved predictions without refitting the models. The post-test counts in Section 8 use the original decisions without altering the pair set.

## References

Blossfeld, Kevin, and Ahmad Ajakh. 2026. *What Do U.S. Treasury Auction Performance Measures Say When Dealer Shares Fall? Primary Dealer Balance Sheet and Repo Market Conditions, Yields, and Bidder Allocations, 2019 to 2026*. SSRN working paper 7778438, December 2. <https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7778438>.

Bureau of the Fiscal Service. n.d. *Treasury Securities Auctions Data*. Fiscal Data, accessed December 25, 2026. <https://fiscaldata.treasury.gov/datasets/treasury-securities-auctions-data/>.

Diebold, Francis X., and Roberto S. Mariano. 1995. *Comparing Predictive Accuracy*. Journal of Business and Economic Statistics 13(3), 253–263. <https://ideas.repec.org/a/bes/jnlbes/v13y1995i3p253-63.html>.

Fleming, Michael J. 2007. *Who Buys Treasury Securities at Auction?* Current Issues in Economics and Finance 13(1), Federal Reserve Bank of New York. <https://www.newyorkfed.org/medialibrary/media/research/current_issues/ci13-1.pdf>.

Fleming, Michael J., and Sean Myers. 2013. *Primary Dealers’ Waning Role in Treasury Auctions*. Liberty Street Economics, Federal Reserve Bank of New York, February 20. <https://libertystreeteconomics.newyorkfed.org/2013/02/primary-dealers-waning-role-in-treasury-auctions/>.

Geifman, Yonatan, and Ran El-Yaniv. 2017. *Selective Classification for Deep Neural Networks*. arXiv 1705.08500. <https://arxiv.org/abs/1705.08500>.

Gneiting, Tilmann, and Adrian E. Raftery. 2007. *Strictly Proper Scoring Rules, Prediction, and Estimation*. Journal of the American Statistical Association 102, 359–378. <https://doi.org/10.1198/016214506000001437>.

Grzenda, Maciej, Heitor Murilo Gomes, and Albert Bifet. 2020. *Delayed labelling evaluation for data streams*. Data Mining and Knowledge Discovery 34, 1237–1266. <https://doi.org/10.1007/s10618-019-00654-y>.

Guo, Chuan, Geoff Pleiss, Yu Sun, and Kilian Q. Weinberger. 2017. *On Calibration of Modern Neural Networks*. Proceedings of Machine Learning Research 70, 1321–1330. <https://proceedings.mlr.press/v70/guo17a.html>.

Heckman, James J. 1977. *Sample Selection Bias As a Specification Error (with an Application to the Estimation of Labor Supply Functions)*. NBER Working Paper 172. <https://www.nber.org/papers/w0172>.

Hortaçsu, Ali, Jakub Kastl, and Allen Zhang. 2017. *Bid Shading and Bidder Surplus in the U.S. Treasury Auction System*. NBER Working Paper 24024. <https://www.nber.org/papers/w24024>.

Inácio, Ricardo, Vitor Cerqueira, Marília Barandas, and Carlos Soares. 2026. *Selective Time Series Forecasting via Metalearning*. arXiv 2606.23448. <https://arxiv.org/abs/2606.23448>.

Künsch, Hans R. 1989. *The Jackknife and the Bootstrap for General Stationary Observations*. The Annals of Statistics 17(3), 1217–1241. <https://doi.org/10.1214/aos/1176347265>.

Shumway, Tyler. 1997. *The Delisting Bias in CRSP Data*. The Journal of Finance 52, 327–340. <https://doi.org/10.1111/j.1540-6261.1997.tb03818.x>.

Somogyi, Fabricius, Jonathan Wallen, and Lingdi Xu. 2025. *What Treasury Auctions Reveal About Investor Demand*. Harvard Business School Working Paper 26-033, December 2 version. <https://www.hbs.edu/ris/Publication%20Files/26-033_9bebc98f-09f9-4485-aae6-972388865b19.pdf>.

U.S. Department of the Treasury. n.d.a. *Investor Class Auction Allotments*. Treasury investor data, accessed December 25, 2026. <https://home.treasury.gov/data/investor-class-auction-allotments>.

U.S. Department of the Treasury. n.d.b. *Investor Class Descriptions*. Treasury investor data, accessed December 25, 2026. <https://home.treasury.gov/system/files/276/investor-class-descriptions.pdf>.

U.S. Department of the Treasury. n.d.c. *Treasury Investor Data*. Treasury publication schedule, accessed December 25, 2026. <https://home.treasury.gov/policy-issues/financing-the-government/treasury-investor-data/>.

U.S. Treasury, Office of Debt Management. 2019. *Brief Overview of Key Data Sources on Foreign Participation in the U.S. Treasury Securities Market*. Treasury Borrowing Advisory Committee materials. <https://home.treasury.gov/system/files/276/Foreign-Participation-in-the-US-Treasury-Securities-Market.pdf>.

Yoo, Donggeun, and In So Kweon. 2019. *Learning Loss for Active Learning*. arXiv 1905.03677. <https://arxiv.org/abs/1905.03677>.
