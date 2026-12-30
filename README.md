# Economic Time Series in Python

[![Tests](https://github.com/hmorao95/econ-time-series-manual/actions/workflows/ci.yml/badge.svg)](https://github.com/hmorao95/econ-time-series-manual/actions/workflows/ci.yml)
[![Docs](https://github.com/hmorao95/econ-time-series-manual/actions/workflows/deploy-book.yml/badge.svg)](https://hmorao95.github.io/econ-time-series-manual/)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)

<div align="center">
📚 <a href="https://hmorao95.github.io/econ-time-series-manual">Read it as a book</a>
</div>
<br>

A practical handbook for economists who manipulate time series in Python:
dates and frequencies, growth rates, aggregation, interpolation and temporal
disaggregation, seasonal adjustment, detrending, business-cycle dating,
crisis dummies and paper-quality figures. Each chapter is a notebook that
runs as written on real data, ending with a summary and exercises. Every
recipe is also packaged in **`econts`**, a toolkit you can import in your
own projects.

![Business-cycle components of Portugal's real GDP](notebooks/00/media/cycles.png)

## 📑 Content

1. **Data extraction and reproducibility**
   - Fetch series by code with the API wrappers
   - Provenance records, byte-identical rebuilds
   - Snapshots that replay offline, revisions and real-time vintages
   - The same steps with INE, the Banco de Portugal (BPstat) and E-REDES
   - Eurostat: the weights of the consumption basket (HICP) by category, for several areas in one request

   [![nbviewer](https://img.shields.io/badge/-View-blue?logo=jupyter&style=flat&labelColor=gray)](https://nbviewer.jupyter.org/github/hmorao95/econ-time-series-manual/blob/main/notebooks/12/data-extraction-reproducibility.ipynb) or [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hmorao95/econ-time-series-manual/blob/main/notebooks/12/data-extraction-reproducibility.ipynb)

2. **Dates, periods and frequencies**
   - `Period` vs `Timestamp`, frequency aliases
   - Making gaps visible, business days and holidays
   - Fiscal years
   - Merging sources with different date conventions

   [![nbviewer](https://img.shields.io/badge/-View-blue?logo=jupyter&style=flat&labelColor=gray)](https://nbviewer.jupyter.org/github/hmorao95/econ-time-series-manual/blob/main/notebooks/01/dates-frequencies.ipynb) or [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hmorao95/econ-time-series-manual/blob/main/notebooks/01/dates-frequencies.ipynb)

3. **Transformations**
   - Growth rates: q/q, SAAR, y/y, Q4/Q4, log differences
   - Carry-over, rebasing, deflating, splicing
   - Demeaning (by regime, month, panel unit) and scaling

   [![nbviewer](https://img.shields.io/badge/-View-blue?logo=jupyter&style=flat&labelColor=gray)](https://nbviewer.jupyter.org/github/hmorao95/econ-time-series-manual/blob/main/notebooks/02/transformations.ipynb) or [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hmorao95/econ-time-series-manual/blob/main/notebooks/02/transformations.ipynb)

4. **Temporal aggregation**
   - Flows, stocks, rates and SAAR flows
   - Incomplete periods
   - Weekly to monthly, fiscal years

   [![nbviewer](https://img.shields.io/badge/-View-blue?logo=jupyter&style=flat&labelColor=gray)](https://nbviewer.jupyter.org/github/hmorao95/econ-time-series-manual/blob/main/notebooks/03/aggregation.ipynb) or [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hmorao95/econ-time-series-manual/blob/main/notebooks/03/aggregation.ipynb)

5. **Interpolation and temporal disaggregation**
   - Filling gaps, Kalman smoother
   - Denton, Chow-Lin and Fernandez
   - Nowcasting a held-out quarter

   [![nbviewer](https://img.shields.io/badge/-View-blue?logo=jupyter&style=flat&labelColor=gray)](https://nbviewer.jupyter.org/github/hmorao95/econ-time-series-manual/blob/main/notebooks/04/interpolation.ipynb) or [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hmorao95/econ-time-series-manual/blob/main/notebooks/04/interpolation.ipynb)

6. **Seasonal adjustment**
   - Testing for seasonality
   - Classical decomposition, STL, MSTL
   - Trading-day and Easter effects, X-13ARIMA-SEATS

   [![nbviewer](https://img.shields.io/badge/-View-blue?logo=jupyter&style=flat&labelColor=gray)](https://nbviewer.jupyter.org/github/hmorao95/econ-time-series-manual/blob/main/notebooks/05/seasonal-adjustment.ipynb) or [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hmorao95/econ-time-series-manual/blob/main/notebooks/05/seasonal-adjustment.ipynb)

7. **Detrending and filtering**
   - Polynomial trends with breaks
   - Hodrick-Prescott filter (two- and one-sided)
   - Hamilton, Baxter-King, Christiano-Fitzgerald

   [![nbviewer](https://img.shields.io/badge/-View-blue?logo=jupyter&style=flat&labelColor=gray)](https://nbviewer.jupyter.org/github/hmorao95/econ-time-series-manual/blob/main/notebooks/06/detrending.ipynb) or [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hmorao95/econ-time-series-manual/blob/main/notebooks/06/detrending.ipynb)

8. **Rolling windows, smoothing, lags and leads**
   - Trailing vs centered averages, EWMA, 3m/3m
   - Rolling volatility, correlations and regressions
   - Expanding windows, lags and leads

   [![nbviewer](https://img.shields.io/badge/-View-blue?logo=jupyter&style=flat&labelColor=gray)](https://nbviewer.jupyter.org/github/hmorao95/econ-time-series-manual/blob/main/notebooks/07/rolling-smoothing.ipynb) or [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hmorao95/econ-time-series-manual/blob/main/notebooks/07/rolling-smoothing.ipynb)

9. **Business cycles**
   - BBQ turning points, phase statistics
   - Stylized facts of the cycle
   - Robust skewness and kurtosis, a principal-component coincident index

   [![nbviewer](https://img.shields.io/badge/-View-blue?logo=jupyter&style=flat&labelColor=gray)](https://nbviewer.jupyter.org/github/hmorao95/econ-time-series-manual/blob/main/notebooks/08/business-cycles.ipynb) or [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hmorao95/econ-time-series-manual/blob/main/notebooks/08/business-cycles.ipynb)

10. **Diagnostics**
   - ADF and KPSS together, Zivot-Andrews
   - ACF, PACF, Ljung-Box
   - Outliers: robust z-scores, dummies, winsorizing

   [![nbviewer](https://img.shields.io/badge/-View-blue?logo=jupyter&style=flat&labelColor=gray)](https://nbviewer.jupyter.org/github/hmorao95/econ-time-series-manual/blob/main/notebooks/09/diagnostics.ipynb) or [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hmorao95/econ-time-series-manual/blob/main/notebooks/09/diagnostics.ipynb)

11. **Crisis dummies and recession bands (Portugal)**
   - Recession chronologies, episodes, grey and hatched bands
   - Episode and slope dummies, event studies
   - Pulse/step/ramp dummies, Markov-switching recession probabilities

   [![nbviewer](https://img.shields.io/badge/-View-blue?logo=jupyter&style=flat&labelColor=gray)](https://nbviewer.jupyter.org/github/hmorao95/econ-time-series-manual/blob/main/notebooks/10/crisis-dummies.ipynb) or [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hmorao95/econ-time-series-manual/blob/main/notebooks/10/crisis-dummies.ipynb)

12. **Paper-quality figures**
   - SVAR impulse responses with bands
   - Specification comparisons, shaded time series
   - Historical decompositions, with housestyle

   [![nbviewer](https://img.shields.io/badge/-View-blue?logo=jupyter&style=flat&labelColor=gray)](https://nbviewer.jupyter.org/github/hmorao95/econ-time-series-manual/blob/main/notebooks/11/paper-figures.ipynb) or [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hmorao95/econ-time-series-manual/blob/main/notebooks/11/paper-figures.ipynb)

13. **Case study: Portuguese tax revenue**
   - Four monthly State tax series (IVA, ISP, IRS, IRC) from the Banco de Portugal
   - Monthly flows, calendar-year and trailing 12-month totals
   - Seasonal adjustment with STL, and detrending with the HP filter

   [![nbviewer](https://img.shields.io/badge/-View-blue?logo=jupyter&style=flat&labelColor=gray)](https://nbviewer.jupyter.org/github/hmorao95/econ-time-series-manual/blob/main/notebooks/13/tax-revenue.ipynb) or [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hmorao95/econ-time-series-manual/blob/main/notebooks/13/tax-revenue.ipynb)

14. **Case study: the Portuguese GDP cycle**
   - Quarterly real GDP since 1977 from the Banco de Portugal (BPstat)
   - HP (two- and one-sided), Hamilton, Baxter-King, Christiano-Fitzgerald and Haar wavelet cycles
   - Which filter lines up with the recession chronology

   [![nbviewer](https://img.shields.io/badge/-View-blue?logo=jupyter&style=flat&labelColor=gray)](https://nbviewer.jupyter.org/github/hmorao95/econ-time-series-manual/blob/main/notebooks/14/portugal-gdp-cycle.ipynb) or [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hmorao95/econ-time-series-manual/blob/main/notebooks/14/portugal-gdp-cycle.ipynb)

15. **Case study: Portuguese industrial production**
   - Monthly industrial production index from INE, raw, calendar-adjusted and adjusted, by branch
   - The typical month, calendar effects, growth rates before and after adjustment
   - Your own STL adjustment against INE's, outliers of 2020, HP trend and cycle

   [![nbviewer](https://img.shields.io/badge/-View-blue?logo=jupyter&style=flat&labelColor=gray)](https://nbviewer.jupyter.org/github/hmorao95/econ-time-series-manual/blob/main/notebooks/15/industrial-production.ipynb) or [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hmorao95/econ-time-series-manual/blob/main/notebooks/15/industrial-production.ipynb)

Reference: [the `econts` toolkit](notebooks/00/toolkit.md) ·
[cheat sheet](notebooks/00/cheatsheet.md) ·
[knowledge test](notebooks/00/knowledge_test.md) ·
[resources](notebooks/00/resources.md)

## 🧰 The `econts` toolkit

```bash
pip install git+https://github.com/hmorao95/econ-time-series-manual
```

```python
import numpy as np
from econts import load
from econts.filters import hamilton_filter, bn_bq_bivariate
from econts.disagg import denton, chow_lin
from econts.cycles import bbq
from econts.dummies import episodes, shade

y = 100 * np.log(load("GDPC1"))               # bundled FRED snapshot
cycle, trend = hamilton_filter(y)
turning_points = bbq(y)
```

Modules: `transform`, `aggregate`, `disagg`, `seasonal`, `filters`,
`cycles`, `dummies`, `diagnostics`, `svar`. The
[toolkit page](notebooks/00/toolkit.md) lists every function and the chapter
that explains it. The [API reference](https://hmorao95.github.io/econ-time-series-manual/api/)
documents every argument and return value. `load(series_id, online=True)` fetches
any FRED series.

### Command line

Installing the toolkit also installs an `econts` command (python-fire), for
shell scripts or Stata/MATLAB pipelines. A source is a CSV file (first column
dates) or a FRED id; results print, or go to a CSV with `--out`:

```bash
econts series                                            # bundled FRED ids
econts load GDPC1 --out gdp.csv
econts growth CPIAUCSL --kind yoy
econts aggregate PAYEMS --freq QS --how mean
econts filter gdp.csv --log --method hamilton --out cycle.csv
econts disagg GDPC1 --indicators INDPRO,PAYEMS --method chow-lin --out gdp_m.csv
econts seasonal RSXFSN --calendar --out sales_sa.csv
econts bbq GDPC1 --log
econts unitroot UNRATE
econts outliers ICSA --log
```

`econts <command> --help` lists every flag. Filter methods: `hp`, `hp1`
(one-sided HP), `hamilton`, `bk`, `cf`, `bn`, `poly`, `haar`. Expected errors
(a missing file, an unknown method) print one line and exit with code 1.

## 🚀 Running the notebooks

Open any chapter in Colab with the buttons above (the first cell installs the
toolkit), or locally:

```bash
git clone https://github.com/hmorao95/econ-time-series-manual
cd econ-time-series-manual
uv sync                                  # or: pip install -e ".[book]" jupyterlab
uv run --with jupyterlab jupyter lab notebooks
```

## ⚒ Development

```bash
uv run pytest                                      # toolkit tests + every notebook
uv run python scripts/execute_notebooks.py         # re-run notebooks, save outputs
uv run jupyter-book build .                        # build the book into _build/html
uv run python scripts/fetch_data.py                # refresh the FRED snapshot
```

Notebooks are stored with their outputs. Refreshing the data can change
numbers quoted in the text (FRED revises history): re-run the notebooks and
reread the quoted figures afterwards.

In a clone, `uv sync` uses Python 3.12, set in `.python-version` (uv downloads
it if needed). On Windows, avoid 3.10 and 3.11 in a clone whose path has
non-ASCII characters, such as `C:\Users\João\...`. Those versions read the
editable install's `.pth` file in the ANSI code page, so the path comes out
garbled and `import econts` fails with `ModuleNotFoundError`. On 3.10, setting
`PYTHONUTF8=1` fixes it. On 3.11 it does not, so move the clone to an
ASCII-only path or set `PYTHONPATH=src`. A regular, non-editable install is not
affected.

## Credits

The structure follows Filippo Maria Bianchi's
[Time series analysis with Python](https://github.com/FilippoMB/python-time-series-handbook).
Several recipes port functions of Filippo Ferroni's
[Empirical Macro Toolbox](https://naffe15.github.io/EMT/) (MATLAB); chapter 12
uses [housestyle](https://github.com/hmorao95/housestyle). Data: FRED,
Federal Reserve Bank of St. Louis (series from BEA, BLS, Census, the Federal
Reserve Board, DOL, EIA, Eurostat and the OECD).

## License

MIT.
