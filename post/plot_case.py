"""Plot initial residuals for a case: python post/plot_case.py <case>."""
import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from foam_io import read_function_object


def plot_residuals(data, output):
    fig, ax = plt.subplots(figsize=(8, 5))
    for column in data.columns:
        if column.endswith("_initial"):
            ax.semilogy(data["Time"], data[column], label=column.removesuffix("_initial"))
    ax.set_xlabel("Iteration")
    ax.set_ylabel("Initial residual")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(output, dpi=150)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", type=Path)
    case = parser.parse_args().case
    output = case / "residuals.png"
    plot_residuals(read_function_object(case, "solverInfo"), output)
    print(f"wrote {output}")


if __name__ == "__main__":
    main()
