import os
import random
import time
import builtins
import matplotlib.pyplot as plt

from algorithms import north_west, balas_hammer
from stepping_stone import stepping_stone_method


def generate_random_problem(n):
    costs = [[random.randint(1, 100) for _ in range(n)] for _ in range(n)]
    temp = [[random.randint(1, 100) for _ in range(n)] for _ in range(n)]
    provisions = [sum(temp[i][j] for j in range(n)) for i in range(n)]
    orders = [sum(temp[i][j] for i in range(n)) for j in range(n)]
    return costs, provisions, orders


def measure_cpu_time(func, *args):
    start = time.process_time()
    func(*args)
    return time.process_time() - start


def run_complexity_study():
    n_values = [10, 40, 100, 400, 1000, 4000, 10000]
    metrics = ['theta_NW', 'theta_BH', 't_NW', 't_BH']
    results = {n: {k: [] for k in metrics} for n in n_values}

    # on coupe les print pour ne pas polluer les mesures
    original_print = builtins.print
    builtins.print = lambda *a, **k: None

    for n in n_values:
        original_print(f"Running tests for n = {n}...")
        for trial in range(100):
            costs, provisions, orders = generate_random_problem(n)

            results[n]['theta_NW'].append(
                measure_cpu_time(north_west, n, n, provisions, orders)
            )
            results[n]['theta_BH'].append(
                measure_cpu_time(balas_hammer, n, n, costs, provisions, orders)
            )

            nw_init = north_west(n, n, provisions, orders)
            bh_init = balas_hammer(n, n, costs, provisions, orders)

            results[n]['t_NW'].append(
                measure_cpu_time(stepping_stone_method, n, n, costs, provisions, orders, nw_init)
            )
            results[n]['t_BH'].append(
                measure_cpu_time(stepping_stone_method, n, n, costs, provisions, orders, bh_init)
            )

    builtins.print = original_print

    # sommes et ratio
    for n in n_values:
        results[n]['sum_NW'] = [a + b for a, b in zip(results[n]['theta_NW'], results[n]['t_NW'])]
        results[n]['sum_BH'] = [a + b for a, b in zip(results[n]['theta_BH'], results[n]['t_BH'])]
        results[n]['ratio'] = []
        for a, b in zip(results[n]['sum_NW'], results[n]['sum_BH']):
            if b > 0:
                results[n]['ratio'].append(a / b)

    return n_values, results


def plot_metric(n_values, results, metric, title, filename):
    plt.figure(figsize=(10, 6))
    max_vals = []
    for n in n_values:
        vals = results[n][metric]
        plt.scatter([n] * len(vals), vals, alpha=0.4, s=12)
        max_vals.append(max(vals) if vals else 0)

    plt.plot(n_values, max_vals, 'r-o', label='Worst case (upper envelope)')
    plt.title(title)
    plt.xlabel("Problem size n")
    plt.ylabel("CPU time (s)" if metric != 'ratio' else "Ratio")
    plt.xscale('log')
    if metric != 'ratio':
        plt.yscale('log')
    plt.legend()
    plt.grid(True)
    plt.savefig(f"plots/{filename}")
    plt.close()


if __name__ == "__main__":
    os.makedirs("plots", exist_ok=True)
    n_vals, final_results = run_complexity_study()

    print("Generating plots...")
    plot_metric(n_vals, final_results, 'theta_NW', 'theta_NW(n) - North-West', 'plot_theta_NW.png')
    plot_metric(n_vals, final_results, 'theta_BH', 'theta_BH(n) - Balas-Hammer', 'plot_theta_BH.png')
    plot_metric(n_vals, final_results, 't_NW', 't_NW(n) - Stepping-stone (NW init)', 'plot_t_NW.png')
    plot_metric(n_vals, final_results, 't_BH', 't_BH(n) - Stepping-stone (BH init)', 'plot_t_BH.png')
    plot_metric(n_vals, final_results, 'sum_NW', '(theta_NW + t_NW)(n)', 'plot_sum_NW.png')
    plot_metric(n_vals, final_results, 'sum_BH', '(theta_BH + t_BH)(n)', 'plot_sum_BH.png')
    plot_metric(n_vals, final_results, 'ratio', '(t_NW + theta_NW) / (t_BH + theta_BH)', 'plot_ratio.png')

    print("Done.")
