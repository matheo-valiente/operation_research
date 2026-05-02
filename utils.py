def read_data(file_path):
    with open(file_path, 'r') as f:
        tokens = []
        for line in f.readlines():
            tokens.extend(line.split())

    idx = 0
    n = int(tokens[idx]); idx += 1
    m = int(tokens[idx]); idx += 1

    costs = []
    provisions = []
    for i in range(n):
        row = []
        for j in range(m):
            row.append(int(tokens[idx])); idx += 1
        costs.append(row)
        provisions.append(int(tokens[idx])); idx += 1

    orders = []
    for j in range(m):
        orders.append(int(tokens[idx])); idx += 1

    return n, m, costs, provisions, orders


def display_matrix(title, n, m, matrix, provisions=None, orders=None):
    print(f"--- {title} ---")
    col_w = 9

    header = "      "
    for j in range(m):
        header += f"{'C' + str(j+1):<{col_w}}"
    if provisions is not None:
        header += "Prov"
    print(header)

    for i in range(n):
        row_str = f"{'P' + str(i+1):<6}"
        for j in range(m):
            v = matrix[i][j]
            cell = str(v) if v is not None else "-"
            row_str += f"{cell:<{col_w}}"
        if provisions is not None:
            row_str += str(provisions[i])
        print(row_str)

    if orders is not None:
        cmd_str = f"{'Ord':<6}"
        for j in range(m):
            cmd_str += f"{orders[j]:<{col_w}}"
        print(cmd_str)
    print()


def display_costs(n, m, costs, provisions, orders):
    display_matrix("COST MATRIX", n, m, costs, provisions, orders)


def display_proposal(n, m, proposal, provisions, orders):
    display_matrix("TRANSPORTATION PROPOSAL", n, m, proposal, provisions, orders)


def display_potentials(potentials_p, potentials_c):
    print("--- POTENTIALS ---")
    for i, p in enumerate(potentials_p):
        print(f"  u(P{i+1}) = {p}")
    for j, c in enumerate(potentials_c):
        print(f"  v(C{j+1}) = {c}")
    print()


def display_marginal_costs(n, m, marginal_costs):
    display_matrix("MARGINAL COSTS", n, m, marginal_costs)


def display_potential_costs(n, m, u, v):
    matrix = []
    for i in range(n):
        row = []
        for j in range(m):
            if u[i] is not None and v[j] is not None:
                row.append(u[i] + v[j])
            else:
                row.append(None)
        matrix.append(row)
    display_matrix("POTENTIAL COSTS", n, m, matrix)


def display_subgraphs(components):
    print("--- CONNECTED SUB-GRAPHS ---")
    for k, comp in enumerate(components, 1):
        print(f"  Sub-graph {k}: {sorted(comp)}")
    print()
