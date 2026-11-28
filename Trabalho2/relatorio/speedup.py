import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def plot_speedup_with_error(csv_filepath, save_path=None):
    # 1. Read and aggregate CSV data
    df = pd.read_csv(csv_filepath)
    df.columns = df.columns.str.strip()

    stats = (
        df.groupby("np")["t"]
        .agg(mean="mean", std="std", count="count")
        .reset_index()
        .sort_values("np")
    )
    stats["std"] = stats["std"].fillna(0.0)

    # 2. Extract baseline (np == 1)
    baseline_row = stats[stats["np"] == 1]
    if baseline_row.empty:
        raise ValueError("Baseline 'np = 1' is required in the CSV to compute speedup.")

    t1_mean = baseline_row["mean"].values[0]
    t1_std = baseline_row["std"].values[0]

    # 3. Compute Speedup: S(p) = T_1 / T_p
    stats["speedup"] = t1_mean / stats["mean"]

    # Error propagation for division S = T_1 / T_p:
    # sigma_S = S * sqrt((sigma_T1 / T_1)^2 + (sigma_Tp / T_p)^2)
    stats["speedup_std"] = stats["speedup"] * np.sqrt(
        (t1_std / t1_mean) ** 2 + (stats["std"] / stats["mean"]) ** 2
    )
    # Set error bar to 0 at np=1 since S(1) = 1.0 by definition
    stats.loc[stats["np"] == 1, "speedup_std"] = 0.0

    # 4. Setup figure
    fig, ax = plt.subplots(figsize=(9, 6), dpi=100)

    # 5. Plot Ideal Linear Speedup reference (S = np)
    ax.plot(
        stats["np"],
        stats["np"],
        linestyle=":",
        color="#2ca02c",
        linewidth=1.8,
        label="Speedup linear (S = np)",
    )

    # 6. Plot Measured Speedup with error bars
    ax.errorbar(
        stats["np"],
        stats["speedup"],
        yerr=stats["speedup_std"],
        fmt="-o",
        color="#1f77b4",
        ecolor="#1f77b4",
        elinewidth=1.5,
        capsize=4,
        capthick=1.5,
        linewidth=2,
        markersize=6,
        label="Speedup",
    )

    # 8. Formatting and labels
    ax.set_title("Speedup  S(p) = T₁ / Tₚ", fontsize=13, fontweight="bold")
    ax.set_xlabel("N_MPI", fontsize=11)
    ax.set_ylabel("Speedup", fontsize=11)
    ax.set_xticks(stats["np"])
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend(loc="upper left", framealpha=0.9, fontsize=10)

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, bbox_inches="tight")
        plt.close()
        print(f"Speedup plot saved to: {save_path}")
    else:
        plt.show()


if __name__ == "__main__":
    plot_speedup_with_error("npVars.csv", 'speedup')