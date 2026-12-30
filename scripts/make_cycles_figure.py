"""Draw the figure at the top of the README: the cycle of Portugal's real GDP.

Replays the committed BPstat snapshot of chapter 14 (no network) and applies the
six filters of chapter 7. Writes ``notebooks/00/media/cycles.png``.

Run from the repository root: ``uv run python scripts/make_cycles_figure.py``.
"""

from __future__ import annotations

import os
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from econts import DATA_DIR
from econts.filters import (
    bk,
    cf,
    haar_cycle,
    hamilton_filter,
    hp,
    hp_one_sided,
    poly_detrend,
)

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / "notebooks" / "14" / "snapshot-bpstat-gdp"
GDP_ID = (
    12562600  # BPstat: TSPE, GDP, quarterly, chain-linked volume, millions of euros
)


def main() -> None:
    os.environ["WRAPKIT_SNAPSHOT"] = "replay"  # read the saved answers, no network
    os.environ["WRAPKIT_SNAPSHOT_DIR"] = str(SNAPSHOT)
    import bpstat

    with bpstat.BPStatClient() as client:
        gdp = client.get_observations(GDP_ID, start="1977", end="2025", tidy=True)
    y = 100 * np.log(gdp.set_index("date")["value"])
    y.index.freq = "QS"

    raw = pd.read_csv(DATA_DIR / "pt_recessions.txt", sep="\t")
    dates = pd.to_datetime(raw["data"], format="%d/%m/%Y")
    rec = (
        pd.Series(raw["indicador"].to_numpy(), index=dates)
        .asfreq("QS")
        .reindex(y.index)
    )

    cycles = pd.DataFrame(
        {
            "HP": hp(y)[0],
            "HP one-sided": hp_one_sided(y)[0],
            "Hamilton": hamilton_filter(y)[0],
            "BK": bk(y),
            "CF": cf(y)[0],
            "wavelet": haar_cycle(poly_detrend(y, order=1)[0])[0],
        }
    )

    plt.rcParams.update(
        {
            "axes.grid": True,
            "grid.alpha": 0.3,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "legend.frameon": False,
        }
    )
    on = rec.fillna(0).astype(bool)
    starts = on.index[on & ~on.shift(1, fill_value=False)]
    ends = on.index[on & ~on.shift(-1, fill_value=False)]
    fig, axes = plt.subplots(2, 1, figsize=(8, 6), sharex=True)
    cycles.loc["1980":, ["HP", "HP one-sided", "Hamilton"]].plot(ax=axes[0])
    cycles.loc["1980":, ["BK", "CF", "wavelet"]].plot(ax=axes[1])
    for ax in axes:
        for s, e in zip(starts, ends, strict=True):
            ax.axvspan(s, e + pd.offsets.QuarterEnd(0), color="0.85", lw=0, zorder=0)
        ax.axhline(0, color="k", lw=0.6)
        ax.set_ylabel("% of trend")
    axes[1].set_xlabel("")
    axes[0].set_title("Portugal real GDP cycle (BPstat), recessions shaded")
    fig.tight_layout()
    out = ROOT / "notebooks" / "00" / "media" / "cycles.png"
    fig.savefig(out, dpi=100)
    print("wrote", out)


if __name__ == "__main__":
    main()
