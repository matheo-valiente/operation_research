def calculate_total_cost(n, m, costs, proposal):
    total = 0
    for i in range(n):
        for j in range(m):
            if isinstance(proposal[i][j], (int, float)) and proposal[i][j] > 0:
                total += costs[i][j] * proposal[i][j]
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
    
    while active_rows and active_cols:
        penalties_r = {}
        for i in active_rows:
            avail_c = sorted([costs[i][j] for j in active_cols])
            penalties_r[i] = avail_c[1] - avail_c[0] if len(avail_c) > 1 else avail_c[0]
            
        penalties_c = {}
        for j in active_cols:
            avail_c = sorted([costs[i][j] for i in active_rows])
            penalties_c[j] = avail_c[1] - avail_c[0] if len(avail_c) > 1 else avail_c[0]
            
        print(f"Row penalties: {penalties_r}")
        print(f"Column penalties: {penalties_c}")
        
        max_p_r = max(penalties_r.values()) if penalties_r else -1
        max_p_c = max(penalties_c.values()) if penalties_c else -1
        
        if max_p_r >= max_p_c:
            target_i = [k for k, v in penalties_r.items() if v == max_p_r][0]
            target_j = sorted(active_cols, key=lambda x: costs[target_i][x])[0]
            print(f"Max penalty in row P{target_i+1}. Choice of edge ({target_i+1}, {target_j+1})")
        else:
            target_j = [k for k, v in penalties_c.items() if v == max_p_c][0]
            target_i = sorted(active_rows, key=lambda x: costs[x][target_j])[0]
            print(f"Max penalty in column C{target_j+1}. Choice of edge ({target_i+1}, {target_j+1})")
            
        quantity = min(p_temp[target_i], c_temp[target_j])
        proposal[target_i][target_j] = quantity
        p_temp[target_i] -= quantity
        c_temp[target_j] -= quantity
        
        if p_temp[target_i] == 0:
            active_rows.remove(target_i)
        elif c_temp[target_j] == 0:
            active_cols.remove(target_j)
            
    return proposal