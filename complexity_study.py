import random
import time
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
    start_time = time.process_time()
    func(*args)
    end_time = time.process_time()
    return end_time - start_time

def run_complexity_study():
    n_values = [10, 40, 100, 400, 1000, 4000, 10000]
    results = {n: {'theta_NW': [], 'theta_BH': [], 't_NW': [], 't_BH': []} for n in n_values}
    
    for n in n_values:
        print(f"Running tests for n = {n}...")
        for _ in range(100):
            costs, provisions, orders = generate_random_problem(n)
            
            results[n]['theta_NW'].append(measure_cpu_time(north_west, n, n, provisions, orders))
            results[n]['theta_BH'].append(measure_cpu_time(balas_hammer, n, n, costs, provisions, orders))
            
            nw_init = north_west(n, n, provisions, orders)
            bh_init = balas_hammer(n, n, costs, provisions, orders)
            
            results[n]['t_NW'].append(measure_cpu_time(stepping_stone_method, n, n, costs, provisions, orders, nw_init))
            results[n]['t_BH'].append(measure_cpu_time(stepping_stone_method, n, n, costs, provisions, orders, bh_init))
            
    return n_values, results

def plot_results(n_values, results, metric, title):
    """Plots scatter plot and upper envelope."""
    plt.figure(figsize=(10, 6))
    max_times = []
    for n in n_values:
        times = results[n][metric]
        plt.scatter([n] * len(times), times, alpha=0.5, s=10)
        if times:  
            max_times.append(max(times))
        else:
            max_times.append(0)
    
    plt.plot(n_values, max_times, 'r-', label='Pire cas (Enveloppe supérieure)')
    plt.title(title)
    plt.xlabel('Taille n')
    plt.ylabel('Temps CPU (s)')
    plt.legend()
    plt.grid(True)
    plt.savefig(f"plot_{metric}.png")
    plt.show()

if __name__ == "__main__":
    import builtins
    original_print = builtins.print
    builtins.print = lambda *args, **kwargs: None 
    
    n_vals, final_results = run_complexity_study()
    
    builtins.print = original_print
    print("Graph generation...")
    plot_results(n_vals, final_results, 'theta_NW', 'Complexité Nord-Ouest')
    plot_results(n_vals, final_results, 'theta_BH', 'Complexité Balas-Hammer')