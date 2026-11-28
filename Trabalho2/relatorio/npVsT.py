# import pandas as pd
# import matplotlib.pyplot as plt


# def plot_scaling_with_error(csv_filepath, save_path=None):
#     # 1. Read CSV data
#     df = pd.read_csv(csv_filepath)
#     df.columns = df.columns.str.strip()

#     # 2. Group by 'np' and calculate mean and standard deviation of 't'
#     stats = (
#         df.groupby("np")["t"]
#         .agg(mean="mean", std="std", count="count")
#         .reset_index()
#     )
#     # Fill NaN std with 0 in case an 'np' value only has a single sample
#     stats["std"] = stats["std"].fillna(0.0)

#     # Optional: if you prefer Standard Error of the Mean (SEM) instead of SD:
#     # stats['sem'] = stats['std'] / (stats['count'] ** 0.5)

#     # 3. Setup figure
#     fig, ax = plt.subplots(figsize=(9, 6), dpi=100)

#     # 4. Plot mean execution time with error bars
#     ax.errorbar(
#         stats["np"],
#         stats["mean"],
#         yerr=stats["std"],
#         fmt="-o",
#         color="#1f77b4",
#         ecolor="#1f77b4",
#         elinewidth=1.5,
#         capsize=4,
#         capthick=1.5,
#         linewidth=2,
#         markersize=6,
#         label="Tempo médio",
#     )

#     # 5. Add vertical dashed line at np = 8
#     ax.axvline(
#         x=7,
#         color="#d62728",
#         linestyle="--",
#         linewidth=1.8,
#         label="oversubscribe",
#     )

#     # 6. Formatting and labels
#     ax.set_title("Tempo de execução vs. Número de processos N_mpi", fontsize=13, fontweight="bold")
#     ax.set_xlabel("N_mpi", fontsize=11)
#     ax.set_ylabel("t (s)", fontsize=11)
#     ax.set_xticks(stats["np"])
#     ax.grid(True, linestyle="--", alpha=0.5)
#     ax.legend(loc="upper right", framealpha=0.9, fontsize=10)

#     plt.tight_layout()

#     if save_path:
#         plt.savefig(save_path, bbox_inches="tight")
#         plt.close()
#         print(f"Plot saved to: {save_path}")
#     else:
#         plt.show()


# if __name__ == "__main__":
#     plot_scaling_with_error("npVars.csv")

import pandas as pd
import matplotlib.pyplot as plt


def plot_scaling_with_broken_yaxis(csv_filepath, save_path=None):
    # 1. Read and aggregate CSV data
    df = pd.read_csv(csv_filepath)
    df.columns = df.columns.str.strip()

    stats = (
        df.groupby("np")["t"]
        .agg(mean="mean", std="std", count="count")
        .reset_index()
    )
    stats["std"] = stats["std"].fillna(0.0)

    # 2. Create two stacked subplots sharing the X-axis
    # height_ratios adjusts the visual size of the upper (>10) vs lower (<6) regions
    fig, (ax_top, ax_bottom) = plt.subplots(
        2, 1, sharex=True, figsize=(9, 6.5), dpi=100, gridspec_kw={"height_ratios": [1, 2]}
    )
    fig.subplots_adjust(hspace=0.08)

    # 3. Plot the exact same data and vertical line on both axes
    for ax in (ax_top, ax_bottom):
        ax.errorbar(
            stats["np"],
            stats["mean"],
            yerr=stats["std"],
            fmt="-o",
            color="#1f77b4",
            ecolor="#1f77b4",
            elinewidth=1.5,
            capsize=4,
            capthick=1.5,
            linewidth=2,
            markersize=6,
            label="Tempo médio",
        )
        ax.axvline(
            x=7,
            color="#d62728",
            linestyle="--",
            linewidth=1.8,
            label="oversubscribe",
        )
        ax.grid(True, linestyle="--", alpha=0.5)

    # 4. Set Y-axis limits to create the 6 -> 10 gap
    y_max = (stats["mean"] + stats["std"]).max()
    ax_top.set_ylim(10, max(12, y_max * 1.08))  # Upper region: 10 and above
    ax_bottom.set_ylim(0, 5)                    # Lower region: 0 to 6

    # 5. Hide the spines between ax_top and ax_bottom
    ax_top.spines["bottom"].set_visible(False)
    ax_bottom.spines["top"].set_visible(False)
    ax_top.xaxis.tick_top()
    ax_top.tick_params(labeltop=False)  # Hide top x-tick labels
    ax_bottom.xaxis.tick_bottom()

    # 6. Draw diagonal break marks (//) on the Y-axis spines
    d = 0.015  # Size of diagonal break lines in axes coordinates
    kwargs = dict(color="k", clip_on=False, linewidth=1.2)

    # Bottom of upper subplot
    ax_top.plot((-d, +d), (-d, +d), transform=ax_top.transAxes, **kwargs)
    ax_top.plot((1 - d, 1 + d), (-d, +d), transform=ax_top.transAxes, **kwargs)

    # Top of lower subplot
    ax_bottom.plot((-d, +d), (1 - d, 1 + d), transform=ax_bottom.transAxes, **kwargs)
    ax_bottom.plot((1 - d, 1 + d), (1 - d, 1 + d), transform=ax_bottom.transAxes, **kwargs)

    # 7. Labels, title, and legend
    ax_top.set_title("Tempo de execução vs. Número de processos N_mpi", fontsize=13, fontweight="bold")
    ax_bottom.set_xlabel("N_mpi", fontsize=11)
    fig.supylabel("t (s)", fontsize=11)

    ax_bottom.set_xticks(stats["np"])
    ax_top.legend(loc="upper left", framealpha=0.9, fontsize=10)

    if save_path:
        plt.savefig(save_path, bbox_inches="tight")
        plt.close()
        print(f"Plot saved to: {save_path}")
    else:
        plt.show()


if __name__ == "__main__":
    plot_scaling_with_broken_yaxis("npVars.csv", 'npVsTLocalhost')