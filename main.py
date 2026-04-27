import sys
from utils import read_data, display_costs, display_proposal
from algorithms import north_west, balas_hammer, calculate_total_cost
from stepping_stone import stepping_stone_method 

def main():
    while True:
        choix = input("Tester un problème ? (o/n) : ")
        if choix.lower() != 'o': 
            break
        
        num = input("Numéro du problème (1-12) : ")
        file_path = f"data/probleme_{num}.txt"
        
        n, m, costs, provisions, orders = read_data(file_path)
        display_costs(n, m, costs, provisions, orders)
        
        algo = input("Algorithme (nw/bh) : ").lower()
        if algo == 'nw':
            proposal = north_west(n, m, provisions, orders)
        elif algo == 'bh':
            proposal = balas_hammer(n, m, costs, provisions, orders)
        else:
            continue
            
        stepping_stone_method(n, m, costs, provisions, orders, proposal)

if __name__ == "__main__":
    main()