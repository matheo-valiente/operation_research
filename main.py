from utils import read_data, display_costs
from algorithms import north_west, balas_hammer
from stepping_stone import stepping_stone_method


def main():
    while True:
        choix = input("Test a transportation problem ? (y/n) : ")
        if choix.lower().strip() != 'y':
            break

        num = input("Problem number (1-12) : ").strip()
        file_path = f"data/probleme_{num}.txt"

        try:
            n, m, costs, provisions, orders = read_data(file_path)
        except FileNotFoundError:
            print(f"File not found: {file_path}")
            continue

        print(f"\nProblem {num} : {n} suppliers x {m} customers\n")
        display_costs(n, m, costs, provisions, orders)

        algo = input("Algorithm for initial proposal (nw / bh) : ").strip().lower()
        if algo == 'nw':
            print("\nInitial proposal: North-West\n")
            proposal = north_west(n, m, provisions, orders)
        elif algo == 'bh':
            print("\nInitial proposal: Balas-Hammer\n")
            proposal = balas_hammer(n, m, costs, provisions, orders)
        else:
            print("Unknown algorithm.")
            continue

        stepping_stone_method(n, m, costs, provisions, orders, proposal)
        print()


if __name__ == "__main__":
    main()
