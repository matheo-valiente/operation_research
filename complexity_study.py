import random
import time
import matplotlib.pyplot as plt
from algorithms import north_west, balas_hammer
from stepping_stone import stepping_stone_method

def generate_random_problem(n):
    """Generates a random square transportation problem where n=m[cite: 169]."""
    costs = [[random.randint(1, 100) for _ in range(n)] for _ in range(n)]
    temp = [[random.randint(1, 100) for _ in range(n)] for _ in range(n)]
    provisions = [sum(temp[i][j] for j in range(n)) for i in range(n)]
    orders = [sum(temp[i][j] for i in range(n)) for j in range(n)]
    return costs, provisions, orders

def measure_cpu_time(func, *args):
    """Measures CPU execution time[cite: 181, 182]."""
    start_time = time.process_time()
    func(*args)
    end_time = time.process_time()
    return end_time - start_time

def run_complexity_study():
    """Executes algorithms 100 times for each n to study complexity[cite: 189, 191]."""
    n_values = [10, 40, 100, 400, 1000] # Limité à 1000 pour un test initial plus rapide
    results = {n: {'theta_NW': [], 'theta_BH': [], 't_NW': [], 't_BH': []} for n in n_values}
    
    for n in n_values:
        print(f"Running tests for n = {n}...")
        for _ in range(100):
            costs, provisions, orders = generate_random_problem(n)
            
            # Times for initial proposals [cite: 184, 185]
            results[n]['theta_NW'].append(measure_cpu_time(north_west, n, n, provisions, orders))
            results[n]['theta_BH'].append(measure_cpu_time(balas_hammer, n, n, costs, provisions, orders))
            
            # Proposals for stepping-stone
            nw_init = north_west(n, n, provisions, orders)
            bh_init = balas_hammer(n, n, costs, provisions, orders)
            
            # Times for stepping-stone optimization [cite: 186, 187]
            results[n]['t_NW'].append(measure_cpu_time(stepping_stone_method, n, n, costs, provisions, orders, nw_init))
            results[n]['t_BH'].append(measure_cpu_time(stepping_stone_method, n, n, costs, provisions, orders, bh_init))
            
    return n_values, results

def plot_results(n_values, results, metric, title):
    """Plots scatter plot and upper envelope[cite: 195, 206, 208]."""
    plt.figure(figsize=(10, 6))
    max_times = []
    for n in n_values:
        times = results[n][metric]
        plt.scatter([n] * 100, times, alpha=0.5, s=10)
        max_times.append(max(times))
    
    plt.plot(n_values, max_times, 'r-', label='Pire cas (Enveloppe supérieure)')
    plt.title(title)
    plt.xlabel('Taille n')
    plt.ylabel('Temps CPU (s)')
    plt.legend()
    plt.grid(True)
    plt.savefig(f"plot_{metric}.png")
    plt.show()

if __name__ == "__main__":
    # Désactiver les prints de stepping_stone pour accélérer l'étude
    import builtins
    original_print = builtins.print
    builtins.print = lambda *args, **kwargs: None 
    
    n_vals, final_results = run_complexity_study()
    
    # Rétablir le print pour les graphiques
    builtins.print = original_print
    print("Génération des graphiques...")
    plot_results(n_vals, final_results, 'theta_NW', 'Complexité Nord-Ouest')
    plot_results(n_vals, final_results, 'theta_BH', 'Complexité Balas-Hammer')