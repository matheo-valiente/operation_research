def calculate_total_cost(n, m, costs, proposal):
    total = 0
    for i in range(n):
        for j in range(m):
            v = proposal[i][j]
            if isinstance(v, (int, float)) and v > 0:
                total += costs[i][j] * v
    return total


def north_west(n, m, provisions, orders):
    proposal = [[0 for _ in range(m)] for _ in range(n)]
    p_temp = list(provisions)
    c_temp = list(orders)

    i, j = 0, 0
    while i < n and j < m:
        quantity = min(p_temp[i], c_temp[j])
        proposal[i][j] = quantity
        p_temp[i] -= quantity
        c_temp[j] -= quantity

        if p_temp[i] == 0:
            i += 1
        elif c_temp[j] == 0:
            j += 1

    return proposal


def balas_hammer(n, m, costs, provisions, orders):
    proposal = [[0 for _ in range(m)] for _ in range(n)]
    p_temp = list(provisions)
    c_temp = list(orders)

    active_rows = list(range(n))
    active_cols = list(range(m))

    step = 1
    while active_rows and active_cols:
        # pénalité = différence entre les deux plus petits coûts
        penalties_r = {}
        for i in active_rows:
            row_costs = sorted(costs[i][j] for j in active_cols)
            if len(row_costs) > 1:
                penalties_r[i] = row_costs[1] - row_costs[0]
            else:
                penalties_r[i] = row_costs[0]

        penalties_c = {}
        for j in active_cols:
            col_costs = sorted(costs[i][j] for i in active_rows)
            if len(col_costs) > 1:
                penalties_c[j] = col_costs[1] - col_costs[0]
            else:
                penalties_c[j] = col_costs[0]

        print(f"--- BH STEP {step} ---")
        print("  Row penalties:    " + ", ".join(f"P{i+1}={p}" for i, p in penalties_r.items()))
        print("  Column penalties: " + ", ".join(f"C{j+1}={p}" for j, p in penalties_c.items()))

        max_p_r = max(penalties_r.values())
        max_p_c = max(penalties_c.values())

        # on choisit la ligne ou la colonne avec la plus grande pénalité
        if max_p_r >= max_p_c:
            target_i = [k for k, v in penalties_r.items() if v == max_p_r][0]
            target_j = min(active_cols, key=lambda x: costs[target_i][x])
            print(f"  Max penalty in row P{target_i+1} (={max_p_r}) -> fill edge P{target_i+1}-C{target_j+1}")
        else:
            target_j = [k for k, v in penalties_c.items() if v == max_p_c][0]
            target_i = min(active_rows, key=lambda x: costs[x][target_j])
            print(f"  Max penalty in column C{target_j+1} (={max_p_c}) -> fill edge P{target_i+1}-C{target_j+1}")

        quantity = min(p_temp[target_i], c_temp[target_j])
        proposal[target_i][target_j] = quantity
        p_temp[target_i] -= quantity
        c_temp[target_j] -= quantity
        print(f"  Quantity assigned: {quantity}\n")

        if p_temp[target_i] == 0:
            active_rows.remove(target_i)
        if c_temp[target_j] == 0 and target_j in active_cols:
            active_cols.remove(target_j)

        step += 1

    return proposal
