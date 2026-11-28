import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker


def plot_speedup(csv_filepath, output_filename="speedup_plot.png"):
    """
    Reads CSV performance data and plots thread speedup:
    - Calculates mean execution time per thread count.
    - Computes Speedup = Time(T_min) / Time(T).
    - Plots ideal linear speedup vs. actual OpenMP and OpenMP+SIMD speedups.
    """
    # Load CSV data
    df = pd.read_csv(csv_filepath)
    
    # Strip whitespace from column names if present
    df.columns = df.columns.str.strip()

    # Aggregate repeat runs by calculating the mean execution time per thread count
    grouped = df.groupby('num_threads')[['exec_time', 'exec_time_simd']].mean().reset_index()
    grouped = grouped.sort_values(by='num_threads')

    # Baseline thread count (lowest thread count in dataset, e.g., 1 or 2)
    base_threads = grouped['num_threads'].min()
    base_time_omp = grouped.loc[grouped['num_threads'] == base_threads, 'exec_time'].values[0]
    base_time_simd = grouped.loc[grouped['num_threads'] == base_threads, 'exec_time_simd'].values[0]

    # Speedup relative to the baseline thread count
    grouped['speedup_omp'] = base_time_omp / grouped['exec_time']
    grouped['speedup_simd'] = base_time_simd / grouped['exec_time_simd']
    grouped['ideal_speedup'] = grouped['num_threads'] / base_threads

    # Set up styling
    plt.figure(figsize=(10, 6), dpi=300)
    plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
    

    # Plot lines
    plt.plot(grouped['num_threads'], grouped['ideal_speedup'], 'k--', label=f'Speedup linear (T={base_threads})', alpha=0.7)
    plt.plot(grouped['num_threads'], grouped['speedup_omp'], 'o-', color='#1f77b4', linewidth=2, markersize=7, label='OMP')
    plt.plot(grouped['num_threads'], grouped['speedup_simd'], 's-', color='#ff7f0e', linewidth=2, markersize=7, label='OMP (SIMD)')

    # Set Log-Log Scale
    ax = plt.gca()
    ax.set_xscale('log', base=2)
    ax.set_yscale('log', base=2)

    # Format ticks cleanly using scalar integer values instead of exponential powers
    ax.xaxis.set_major_formatter(ticker.ScalarFormatter())
    ax.yaxis.set_major_formatter(ticker.ScalarFormatter())

    # Formatting and labels
    plt.title('Speedup vs. Número de threads', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Threads', fontsize=12, labelpad=10)
    plt.ylabel(f'Speedup (T={base_threads})', fontsize=12, labelpad=10)
    plt.xticks(grouped['num_threads'])
    plt.legend(fontsize=11, loc='upper left', frameon=True)
    plt.grid(True, linestyle=':', alpha=0.6)

    # Tight layout and save figure
    plt.tight_layout()
    plt.savefig(output_filename, dpi=300)
    # plt.show()
    print(f"Plot successfully saved to {output_filename}")


# Example usage:
# plot_speedup_loglog("benchmark_results.csv")
# Example usage:
plot_speedup("output_speedup.txt")