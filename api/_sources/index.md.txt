# econts

The toolkit of the book [*Economic Time Series in Python*](https://hmorao95.github.io/econ-time-series-manual/).
It packages the recipes of the chapters as typed functions: growth rates,
temporal aggregation and disaggregation, seasonal adjustment, trend-cycle
filters, business-cycle dating, crisis dummies, stationarity tests and
structural VAR helpers. Every function takes and returns
[pandas](https://pandas.pydata.org/) objects, and a snapshot of the FRED series
used in the book is bundled, so the examples run offline.

```python
import numpy as np
from econts import load
from econts.filters import hamilton_filter

y = 100 * np.log(load("GDPC1"))   # bundled FRED snapshot
cycle, trend = hamilton_filter(y)
```

The import name is `econts`; the distribution is `econts`. Each function names
the chapter of the book that explains it, and the book is the place to learn
when to use which method. These pages are the reference: what each function
takes, returns and raises.

```{toctree}
:maxdepth: 2
:caption: Guide

installation
usage
```

```{toctree}
:maxdepth: 2
:caption: Reference

api
changelog
```
