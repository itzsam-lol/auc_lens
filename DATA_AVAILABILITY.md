# Data availability and rights

## Access

This repository is restricted. There is no public download, open license or standing access arrangement for the original archive. Authorized readers can open [the projected rows](results/frozen.json), [saved arithmetic](results/verified.json) and [reproduction guide](REPRODUCIBILITY.md) here. The guide distinguishes reproduced scores and intervals from tables and figures built partly from archived summaries.

## What this edition contains

The reporting projection is a set of derived numerical facts and model outputs. Within this edition, join by auction date, original term and issue date. The [order file](results/event_order.csv) supplies the original event-key rank for ties without the security identifier. The [case key](results/example.json) identifies the previously selected example. It drops security identifiers, raw class allocations, source spreadsheets, full feeds, account fields, researchers' paths, internal instructions, authorization and execution code. Month, term and auction can still identify a public event. This is not a claim of anonymization. No end investor is identified.

The forecast history comprises 1,153 nominal auctions by auction day from 2010 through 2025. Only 288 test rows are projected. The retained historical evidence supplies the earlier count, prior-release dates, settings and descriptive reports. The private archive is required to authenticate the projection against all original normalized inputs and histories.

## Pinned sources

| Source | Historical evidence | SHA-256 |
|---|---|---|
| [Bureau of the Fiscal Service](https://fiscaldata.treasury.gov/datasets/treasury-securities-auctions-data/) | Legacy auctions_query result response covering 2022–25, captured December 23, 2026 | c0ed3472c639d5d00ec0c07d45e367e80a79dd8091b1d0b9df8b31ca0ee6ebbe |
| [Treasury investor-class allotments](https://home.treasury.gov/data/investor-class-auction-allotments) | Coupon workbook dated December 7, 2026 | 9b1d446109f4e523bab78f18babc6760f3c857375d4fe3ddb3bbfa87b41e4afb |

To investigate provenance separately, consult the official dataset descriptions, [investor categories](https://home.treasury.gov/system/files/276/investor-class-descriptions.pdf) and [schedule](https://home.treasury.gov/policy-issues/financing-the-government/treasury-investor-data/). If you lawfully hold historical copies, compare their SHA-256 values with the table. A fresh download may describe a new schema or revised values. It cannot stand in for a pinned response or prove a first-publication date. No live acquisition is included.

## Reuse boundary

The [Fiscal Data API terms](https://fiscaldata.treasury.gov/api-documentation/) describe reuse of Fiscal Data. [TreasuryDirect terms](https://www.treasurydirect.gov/legal-information/terms/) address government works, other rights and non-endorsement. These statements do not grant unrestricted rights to third-party identifiers or material. Only derived results and original exposition are here. No Treasury endorsement or license to identifiers is implied. See [identifier provider terms](https://www.cusip.com/legal.html).

The paper, original graphics, software and curated results have no assigned project license. Embedded font subsets remain subject to upstream terms. The [font notes](docs/fonts.md) identify them. No raw source, font file or publisher article is distributed in this edition.
