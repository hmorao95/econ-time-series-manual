# Installation

Requires Python 3.10 or newer.

```bash
uv add git+https://github.com/hmorao95/econ-time-series-manual
# or
pip install git+https://github.com/hmorao95/econ-time-series-manual
```

Pin a commit or tag for reproducible projects, for example
`pip install "econts @ git+https://github.com/hmorao95/econ-time-series-manual@v0.3.2"`.

To work on the package itself, clone it and let uv create the environment:

```bash
git clone https://github.com/hmorao95/econ-time-series-manual.git
cd econ-time-series-manual
uv sync
uv run pytest tests/test_econts.py
```

## No API key

`load("GDPC1")` reads a snapshot of FRED series bundled with the package, so
no key or connection is needed. `load(series_id, online=True)` fetches any FRED
series from the FRED website.

## Optional extras

The notebooks of the book need the `book` extra, which adds the plotting and
modelling packages they use:

```bash
pip install "econts[book] @ git+https://github.com/hmorao95/econ-time-series-manual"
```

The API wrappers of chapter 1 are separate packages (`pip install pyecb-client`
and so on) and `econts` does not import them.

## Building these docs

```bash
uv run --group docs sphinx-build docs docs/_build/html
```

Then open `docs/_build/html/index.html`.
