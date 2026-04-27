def read_data(file_path):
    with open(file_path, 'r') as f:
        lines = [line.strip() for line in f.readlines() if line.strip()]
    
    n = int(lines[0])
    m = int(lines[1])
    
    costs = []
    provisions = []
    index = 2
    
    for i in range(n):
        costs_row = []
        for j in range(m):
            costs_row.append(int(lines[index]))
            index += 1
        costs.append(costs_row)
        provisions.append(int(lines[index]))
        index += 1
        
    orders = []
    for j in range(m):
        orders.append(int(lines[index]))
        index += 1
        
    return n, m, costs, provisions, orders

def display_matrix(title, n, m, matrix, provisions=None, orders=None):
    print(f"--- {title} ---")
    
    header = f"{'':<6}" + "".join([f"C{j+1:<9}" for j in range(m)])
    if provisions is not None:
        header += "Prov"
    print(header)
    
    for i in range(n):
        row_str = f"P{i+1:<5}"
        for j in range(m):
            value = matrix[i][j]
            str_value = str(value) if value is not None else "-"
            row_str += f"{str_value:<9}"
        
        if provisions is not None:
            row_str += f"{provisions[i]:<9}"
        print(row_str)
        
    if orders is not None:
        cmd_str = f"{'Ord':<6}" + "".join([f"{orders[j]:<9}" for j in range(m)])
        print(cmd_str)
    print("\n")

def display_costs(n, m, costs, provisions, orders):
    display_matrix("COST MATRIX", n, m, costs, provisions, orders)

def display_proposal(n, m, proposal, provisions, orders):
    display_matrix("TRANSPORTATION PROPOSAL", n, m, proposal, provisions, orders)

def display_potentials(potentials_p, potentials_c):
    print("--- POTENTIALS ---")
    for i, p in enumerate(potentials_p):
        print(f"Potential P{i+1} : {p}")
    for j, c in enumerate(potentials_c):
        print(f"Potential C{j+1} : {c}")
    print("\n")

def display_marginal_costs(n, m, marginal_costs):
    display_matrix("MARGINAL COSTS", n, m, marginal_costs)

def display_potential_costs(n, m, u, v):
    matrix = [[(u[i] + v[j]) if u[i] is not None and v[j] is not None else "-" for j in range(m)] for i in range(n)]
    display_matrix("POTENTIAL COSTS", n, m, matrix)