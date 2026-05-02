import sys
from utils import read_data, display_costs
from algorithms import north_west, balas_hammer
from stepping_stone import stepping_stone_method


def generate_execution_traces(group_number, team_number):
    for problem_id in range(1, 13):
        file_path = f"data/probleme_{problem_id}.txt"
        n, m, costs, provisions, orders = read_data(file_path)

        for algo_type in ['nw', 'bh']:
            trace_filename = f"traces/{group_number}-{team_number}-trace{problem_id}-{algo_type}.txt"
            original_stdout = sys.stdout

            f = open(trace_filename, 'w')
            sys.stdout = f

            print(f"--- Execution trace : problem {problem_id} | algo {algo_type.upper()} ---")
            print(f"--- Group {group_number} - Team {team_number} ---\n")

            display_costs(n, m, costs, provisions, orders)

            if algo_type == 'nw':
                print("Initial proposal: North-West\n")
                proposal = north_west(n, m, provisions, orders)
            else:
                print("Initial proposal: Balas-Hammer\n")
                proposal = balas_hammer(n, m, costs, provisions, orders)

            stepping_stone_method(n, m, costs, provisions, orders, proposal)

            sys.stdout = original_stdout
            f.close()

            print(f"Generated: {trace_filename}")


if __name__ == "__main__":
    generate_execution_traces(3, 7)
