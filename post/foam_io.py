"""Readers for OpenFOAM postProcessing output."""
from pathlib import Path

import pandas as pd


def read_dat(path):
    """Read one .dat file. Column names come from the last '#' header line."""
    columns = None
    with open(path) as f:
        for line in f:
            if not line.startswith("#"):
                break
            columns = line.lstrip("#").split()
    if columns is None:
        raise ValueError(f"no '#' header line in {path}")
    return pd.read_csv(path, sep=r"\s+", comment="#", names=columns)


def read_function_object(case, name):
    """Read postProcessing/<name>/<startTime>/*.dat, joining restarts."""
    root = Path(case) / "postProcessing" / name
    files = sorted(root.glob("*/*.dat"), key=lambda p: float(p.parent.name))
    if not files:
        raise FileNotFoundError(f"no .dat files under {root}")
    data = pd.concat([read_dat(f) for f in files], ignore_index=True)
    # A restart overrides the earlier run where their times overlap.
    data = data.drop_duplicates(subset="Time", keep="last")
    return data.sort_values("Time", ignore_index=True)
