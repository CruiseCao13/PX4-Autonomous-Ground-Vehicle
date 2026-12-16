"""Reconstruction of thesis Appendix 2; not the original source file.

Plots the planned waypoints, not measured vehicle trajectory.
Uses a local equirectangular approximation with longitude correction.
"""
import argparse
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Optional image output path")
    args = parser.parse_args()
    data = np.loadtxt(ROOT / "data" / "waypoints.csv", delimiter=",", skiprows=1)
    ids, lon, lat = data.T
    east = (lon - lon[0]) * 111000 * np.cos(np.deg2rad(lat[0]))
    north = (lat - lat[0]) * 111000

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.plot(east, north, marker="o", linewidth=2)
    for idx, x, y in zip(ids, east, north):
        ax.annotate(f"WP{int(idx)}", (x, y), xytext=(5, 5), textcoords="offset points")
    ax.set(xlabel="East offset (m)", ylabel="North offset (m)",
           title="Planned waypoints — 2025 thesis")
    ax.set_aspect("equal")
    ax.grid(alpha=0.4)
    fig.tight_layout()
    if args.output:
        fig.savefig(args.output, dpi=160)
    else:
        plt.show()

if __name__ == "__main__":
    main()
