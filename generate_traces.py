import sys
from utils import read_data, display_costs, display_proposal
from algorithms import north_west, balas_hammer
from stepping_stone import stepping_stone_method 

def generate_execution_traces(group_number, team_number):
   
    for problem_id in range(1, 13):
        file_path = f"probleme_{problem_id}.txt"
        
        n, m, costs, provisions, orders = read_data(file_path)
        
        for algo_type in ['nw', 'bh']:
            trace_filename = f"{group_number}-{team_number}-trace{problem_id}-{algo_type}.txt"
            original_stdout = sys.stdout
            with open(trace_filename, 'w') as f:
                sys.stdout = f
                print(f"--- Execution Trace: Problem {problem_id} | Algorithm: {algo_type.upper()} ---")
                
                if algo_type == 'nw':
                    proposal = north_west(n, m, provisions, orders)
                elif algo_type == 'bh':
                    proposal = balas_hammer(n, m, costs, provisions, orders) 
                
                display_proposal(n, m, proposal, provisions, orders)
                
                stepping_stone_method(n, m, costs, provisions, orders, proposal)
                
            sys.stdout = original_stdout

if __name__ == "__main__":
    generate_execution_traces(3, 7)