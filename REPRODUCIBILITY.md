# Reproduce the report

Use the extracted root. No historical execution path exists here. Do not substitute a later source vintage. The included record is sufficient for probability arithmetic, paired uncertainty, point MAE, the selection diagnostic and the demo. Original-estimation and source-authentication claims are outside that boundary.

## Check the editorial revision

Run `python -B tests/test_editorial.py -v` with the standard library for join integrity, demo alignment and the manuscript labels. These checks never invoke scoring. The saved example key resolves the date shared by two original terms. The order file preserves the ordering used for ties. Both are for reporting only.

## Minimal offline path

The tested runtime is CPython 3.12 with NumPy 2.3.5. If NumPy is already installed, the following commands need no network or current Treasury data.

~~~powershell
python -B src/auctionlens/verify.py
python -B -m unittest discover -s tests -v
~~~

Expected output includes 288 forecasts, 193 approved pairs, 63 failures, signed gain −0.001292308013, the two uncertainty widths and distinct post-test counts. The verifier compares both populations with the original twelve-decimal report. The tests include the strict event boundary, corrupted keys and time gates, probabilities, calibration, screen, paired intervals, controlled projection, report and table regeneration. Deliberate corruptions exist only in memory. None is empirical evidence.

### Setup from a clean directory

Use a new environment. Installing packages requires ordinary package access or a matching local wheel directory. With a populated wheel cache add --no-index --find-links PATH to the install command. The manual workflow only needs NumPy. No hosted CI execution is claimed.

~~~powershell
py -3.12 -m venv .venv
$p = ".\.venv\Scripts\python.exe"
& $p -m pip install -r requirements.txt -r requirements-paper.txt
& $p -m pip check
& $p -B src/auctionlens/verify.py
& $p -B -m unittest discover -s tests -v
~~~

### Independent arithmetic

Read each entry of results/frozen.json under rows. On approved rows, set z to one only for abs(p − y) > 5. Average (q0 − z)² − (q1 − z)². For each month store the sum and count including zero-count months. For block widths 3 and 6 reset NumPy default_rng(41207). Draw overlapping contiguous blocks uniformly with replacement until the 48-month span is filled. Divide total differences by total counts, redrawing an empty draw. Take percentiles 2.5 and 97.5 across 10,000 draws. The report also checks the earlier cutoff. Conditioning on fitted paths omits some selection and estimation uncertainty.

### Rebuild displays in a disposable copy

The table and figure scripts read the pinned projection and saved summary without scoring. The demo payload generator also checks saved-prediction arithmetic. The input digest must match before arithmetic or generation. The browser payload separates selection fields from later fields but both are locally inspectable. Open demo/index.html directly. No Python process is needed for the app.

~~~powershell
& $p -B scripts/demo.py
& $p -B scripts/tables.py
& $p -B scripts/figures.py
Push-Location paper
tectonic --keep-logs --keep-intermediates main.tex
Pop-Location
& $p -B scripts/markdown.py
~~~

The tested engine is Tectonic 0.17.0 with BibTeX and bundled TeX resources. Its first use may download TeX packages. For fully cached compilation add --only-cached. The Markdown exporter uses Pandoc 3.9 and the generated main.aux. Matplotlib writes PDF, SVG and 360 dpi PNG. Compiler dates, font versions, platform arithmetic and compression can affect bytes. Compare page content and numeric tolerances across environments. The signed-off research data itself must stay byte-identical. Check the [sources index](figures/sources.csv) for plot inputs.

Optional browser audit requires Node 20, Playwright 1.62.1 and Chrome installed separately. Expose Playwright to Node via NODE_PATH or a normal Node installation and run

~~~powershell
node tests/browser.cjs
~~~

Pass a new output directory as a final argument to generate screenshots. The audit blocks network access, exercises every selection, checks 35 filter states, six widths, reveal and hide, both status labels and all retention settings. The browser, TeX engine, environments and system fonts are excluded from this directory.

### Limits

The private audit path additionally verifies all archived records and locked streams on cached copies. Validation data, auction dollar amounts, earlier membership hashes and eight full scenario histories are outside this reporting edition. Their descriptive reports are supplied where possible. Report comparison is distinct from estimating any coefficient. No data revision, retraining or fresh test is implied.
