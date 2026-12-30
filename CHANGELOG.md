# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

The book and the `econts` toolkit share one version. Chapter numbers in older
entries are the numbers of that release; since the changes below, data
extraction is chapter 1, the tax case study is chapter 13, the GDP cycle case study
is chapter 14 and the industrial production case study is chapter 15.

## [Unreleased]

## [0.4.0] - 2026-12-30

### Added

- A Eurostat example in chapter 1 (step 12): the HICP item weights of the twelve
  consumption categories (COICOP divisions) for Portugal and the euro area, 2015
  to 2024, in one request with `eurostat-client`, from a committed snapshot, with
  the category codes and labels. `eurostat-client`
  joins the book's optional dependencies.
- Chapter 15, a case study of Portuguese industrial production: INE's monthly index
  (raw, calendar-adjusted and adjusted, 2005 to 2025, total and fifteen activities,
  from a committed snapshot), with the typical month, growth rates, the calendar
  effect, an STL adjustment checked against INE's, the outliers of 2020, the HP trend
  and cycle, and the same adjustment branch by branch.
- Chapter 14, a case study of the Portuguese GDP cycle: the Banco de Portugal's
  historical quarterly series of real GDP (BPstat, 1977 to 2025, series 12562600,
  from a committed snapshot) split into cycle and trend with the six filters of
  chapter 7, compared in a table and a figure and checked against the recession
  chronology. The figure at the top of the README is now this one, for Portugal
  (`scripts/make_cycles_figure.py` redraws it).
- Chapter 13, a case study of Portuguese tax revenue: four monthly State tax
  series (IVA, ISP, IRS, IRC) from the Banco de Portugal, with their monthly
  flows, annual totals, seasonal adjustment and detrending. It moved out of the
  data extraction chapter, with its committed snapshot, and has its own
  summary and exercises.
- A Sphinx API reference for `econts` in `docs/`, set up like the wrapper
  repositories (autodoc, Google-style docstrings, pydata theme). CI builds it
  with warnings as errors and the book's site publishes it under `/api/`.
- Package metadata for PyPI and GitHub: keywords, classifiers, project URLs
  (documentation, changelog, issues) and a `CITATION.cff`.
- Knowledge test questions for chapters 1, 13, 14 and 15.
- README badges (tests, docs, API reference, Python, uv, Ruff, licence) and
  this changelog.

### Changed

- The book now starts with data extraction and reproducibility (chapter 1,
  formerly chapter 12). Chapters 1 to 11 are now chapters 2 to 12. Folder
  names under `notebooks/` did not change, so links to chapters keep working;
  `_toc.yml` sets the order. Every chapter reference in the text, README, cheat
  sheet, toolkit table, resources and knowledge test is renumbered, and so are
  the chapter references in the toolkit's docstrings.
- Every chapter is rewritten as numbered steps for beginners: a list of the
  steps, a "Before you start" section with the errors a beginner is most likely
  to meet, and for each step what we do, why, the code and what you should see.
  Terms are defined where they first appear, and exercises name the step to
  reread and give a hint. What the code computes did not change.

### Fixed

- Statements in the text that did not match the output, corrected from the
  output: in chapter 5, Chow-Lin is slightly worse than "no change" on
  2026Q3, so only Denton and Fernandez beat it; in chapter 9, BBQ matches 8 of
  12 NBER peaks and 6 of 12 troughs exactly, not "almost every recession within
  a quarter"; in chapter 12, oil shocks explain about 0.2 of the 5.0-point rise
  in unemployment in 2008-09; in chapter 10, the robust rule misses the first
  week of the 2020 claims surge; in chapter 2, old frequency codes now raise an
  error in the installed pandas.

## [0.3.2] - 2026-12-29

### Added

- A tax revenue case study in the data extraction chapter (then chapter 12):
  four monthly State tax series from BPstat, annualised, seasonally adjusted
  and detrended.

## [0.3.1] - 2026-12-29

### Added

- A REN subsection in the data extraction chapter. The REN wrapper is not
  public yet, so the code is shown but not run.

## [0.3.0] - 2026-12-29

### Added

- Chapter 12, data extraction and reproducibility, built on the API wrappers:
  fetching series by code with `pyecb-client`, `ine-pt-client`,
  `bpstat-client` and `eredes-api`, provenance records, byte-identical
  rebuilds, snapshots that replay offline, `update_csv`, and revisions kept as
  real-time vintages. The wrappers need Python 3.12 or newer and are installed
  only for the book; `econts` still supports Python 3.10.

## [0.2.0] - 2026-12-28

### Added

- First release of the handbook (a Jupyter Book with 11 chapters) and of the
  `econts` toolkit: transformations, aggregation, disaggregation, seasonal
  adjustment, filters, cycles, dummies, diagnostics, SVAR tools and bundled
  data, with a command-line interface.
- Ports of the EMT data tools: demeaning, Beveridge-Nelson and Blanchard-Quah
  decompositions, robust moments and principal-component factors.

[Unreleased]: https://github.com/hmorao95/econ-time-series-manual/compare/v0.4.0...HEAD
[0.4.0]: https://github.com/hmorao95/econ-time-series-manual/releases/tag/v0.4.0
[0.3.2]: https://github.com/hmorao95/econ-time-series-manual/releases/tag/v0.3.2
[0.3.1]: https://github.com/hmorao95/econ-time-series-manual/releases/tag/v0.3.1
[0.3.0]: https://github.com/hmorao95/econ-time-series-manual/releases/tag/v0.3.0
[0.2.0]: https://github.com/hmorao95/econ-time-series-manual/releases/tag/v0.2.0
