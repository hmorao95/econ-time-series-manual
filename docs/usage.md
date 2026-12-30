# Usage

Every example runs offline on the bundled FRED snapshot. `econts.SERIES` lists
what is bundled.

## Load, transform, aggregate

```python
import numpy as np
from econts import SERIES, load
from econts.aggregate import aggregate
from econts.transform import growth

cpi = load("CPIAUCSL")                       # monthly consumer prices
growth(cpi, "yoy")                           # year-on-year change, percent
growth(cpi, "annualized")                    # month-on-month, compounded to a year

payrolls = load("PAYEMS")
aggregate(payrolls, "QS", "mean", min_obs=3) # quarterly mean; NaN if a month is missing
```

`growth` never fills gaps: a missing month gives `NaN`, not a wrong rate. See
chapter 3 and chapter 4 of the book.

## Seasonal adjustment

```python
from econts.seasonal import stl_adjust

sales = load("RSXFSN")                       # retail sales, not seasonally adjusted
result = stl_adjust(sales, log=True, calendar=True)
result["sa"].tail()                          # adjusted series, in levels
```

`stl_adjust` returns a data frame with the adjusted series (`sa`, in levels),
the seasonal factor and the calendar effect (both in logs when `log=True`) and
the STL trend. Chapter 6 explains the choices.

## Trend and cycle

```python
from econts.filters import hamilton_filter, hp

y = 100 * np.log(load("GDPC1"))
cycle, trend = hp(y, lamb=1600)              # quarterly smoothing value
cycle, trend = hamilton_filter(y)            # regression filter: uses only past data at each date
```

Every filter that returns a trend and a cycle returns the pair
`(cycle, trend)`, in that order, with `cycle + trend` equal to the input wherever both exist.
Chapter 7 compares them.

## Business cycle dates

```python
from econts.cycles import bbq, phases

turning_points = bbq(y)                      # +1 peak, -1 trough, 0 otherwise
phases(y, turning_points).head()
```

## Stationarity

```python
from econts.diagnostics import unit_root_table

unit_root_table({
    "log GDP": (y, "ct"),                    # "ct": constant and trend
    "unemployment rate": (load("UNRATE"), "c"),
})
```

## Command line

Installing the package also installs an `econts` command, for shell scripts or
Stata and MATLAB pipelines. A source is a CSV file (first column dates) or a
FRED id; results print, or go to a CSV with `--out`:

```bash
econts series                                    # bundled FRED ids
econts load GDPC1 --out gdp.csv
econts growth CPIAUCSL --kind yoy
econts aggregate PAYEMS --freq QS --how mean
econts filter gdp.csv --log --method hamilton --out cycle.csv
econts seasonal RSXFSN --calendar --out sales_sa.csv
econts bbq GDPC1 --log
econts unitroot UNRATE
```

`econts <command> --help` lists every flag. Expected errors (a missing file, an
unknown method) print one line and exit with code 1.
