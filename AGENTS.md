# Agent notes

Two deliverables in one repo, modelled on FilippoMB/python-time-series-handbook:

- **The book**: a Jupyter Book (`_config.yml`, `_toc.yml`) of one notebook
  per chapter in `notebooks/NN/<topic>.ipynb` (the folder number is a stable
  address, not the chapter number: the order, and so the chapter numbers in
  the text, are set by `_toc.yml`; extraction is first, `notebooks/12`, and the
  case studies last, `notebooks/13`, `notebooks/14` and `notebooks/15`), front and back matter in
  `notebooks/00/` (intro, toolkit, cheat sheet, knowledge test, resources).
  Each chapter: setup cell (installs `econts[book]` on Colab) → sections →
  Summary (rules of thumb) → Exercises. Published to GitHub Pages by
  `.github/workflows/deploy-book.yml` (gh-pages branch).
- **The changelog**: `CHANGELOG.md` (Keep a Changelog). Add each change under
  `[Unreleased]`; a release moves it under the new version. The API site shows it.
  A release also bumps `version` and `date-released` in `CITATION.cff`.
- **The API reference**: Sphinx site in `docs/` (autodoc on the toolkit's
  Google-style docstrings, pydata theme, like the wrapper repositories). CI builds
  it with warnings as errors; `deploy-book.yml` publishes it under `/api/` of the
  book's site. A public function needs a docstring with Args and Returns.
- **The toolkit**: the `econts` package in `src/econts/`, one module per
  topic, typed, with docstrings and tests in `tests/test_econts.py`.
  Notebooks keep their recipes inline for teaching, followed by an
  "In your projects" note naming the toolkit function. When a recipe changes
  in a notebook, change the toolkit function and its test too.

- **The CLI**: `econts.cli` (python-fire `_Cli`, methods return text,
  `main()` exits 1 on expected errors), entry point `econts`, tested in
  `tests/test_cli.py` with bundled data only. New toolkit functions that make
  sense from a shell get a subcommand.

Conventions:

- Notebooks are stored **with outputs**. After editing one, re-run it with
  `uv run python scripts/execute_notebooks.py notebooks/NN/<file>.ipynb`.
  `tests/test_notebooks.py` re-runs every notebook with warnings as errors.
  Tag a cell `skip-execution` when it needs an external program (X-13).
- Numbers quoted in the prose come from the bundled FRED snapshot in
  `src/econts/data/`. If you change code or refresh data, re-run the notebook
  and update the quoted numbers.
- Keep chapters short: rules, recipe, pitfalls. New methods must earn their
  place.
- `housestyle` (public, pinned by commit) is an optional extra (`book`) and a
  dev dependency; the toolkit itself must not import it.
- Supported: Python >= 3.10, pandas 2.2+ and 3.x, statsmodels >= 0.15. Write
  code that behaves the same on pandas 2 and 3 (e.g. `pct_change(fill_method=None)`).
- `.python-version` pins the local environment to Python 3.12, the oldest
  version that reads `.pth` files as UTF-8. On Windows, 3.10 and 3.11 read them
  in the ANSI code page, so the editable install breaks when the clone's path
  has non-ASCII characters and `import econts` fails. The supported floor is
  still 3.10: CI picks each job's Python with setup-uv's `python-version`
  input, which sets `UV_PYTHON`. Keep it that way. A `--python` flag on
  `uv sync` alone does not hold, because the next `uv run` reads
  `.python-version` and rebuilds `.venv` on 3.12.
- Workflow: branch, PR, squash-merge when CI is green.
