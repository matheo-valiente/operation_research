from collections import deque
from utils import display_proposal, display_potentials, display_marginal_costs, display_potential_costs
from algorithms import calculate_total_cost

def get_graph(n, m, proposal):
    adj = {f"P{i+1}": [] for i in range(n)}
    for j in range(m):
        adj[f"C{j+1}"] = []
    
    for i in range(n):
        for j in range(m):
            if proposal[i][j] == 'epsilon' or (isinstance(proposal[i][j], (int, float)) and proposal[i][j] > 0):
                u, v = f"P{i+1}", f"C{j+1}"
                adj[u].append(v)
                adj[v].append(u)
    return adj

def test_acyclic_bfs(n, m, proposal):
    adj = get_graph(n, m, proposal)
    visited = set()
    
    for start_node in adj:
        if start_node not in visited:
            queue = deque([(start_node, None)])
            parent_map = {start_node: None}
            
            while queue:
                u, parent = queue.popleft()
                visited.add(u)
                
                for v in adj[u]:
                    if v == parent: 
                        continue
                    if v in parent_map:
                        path_u = []
                        curr = u
                        while curr: 
                            path_u.append(curr)
                            curr = parent_map[curr]
                            
                        path_v = []
                        curr = v
                        while curr: 
                            path_v.append(curr)
                            curr = parent_map[curr]
                            
                        while path_u and path_v and path_u[-1] == path_v[-1]:
                            lca = path_u.pop()
                            path_v.pop()
                            
                        cycle = [lca] + path_v[::-1] + path_u + [lca]
                        print(f"Cycle detected: {' -> '.join(cycle)}")
                        return False, cycle
                    
                    parent_map[v] = u
                    queue.append((v, u))
    return True, None

def maximize_transport_cycle(n, m, proposal, cycle, costs, last_added_edge=None):
    cycle_cells = []
    for k in range(len(cycle) - 1):
        u, v = cycle[k], cycle[k+1]
        if u.startswith('P'):
            i, j = int(u[1:])-1, int(v[1:])-1
        else:
            i, j = int(v[1:])-1, int(u[1:])-1
        cycle_cells.append((i, j))

    if last_added_edge and last_added_edge in cycle_cells:
        idx = cycle_cells.index(last_added_edge)
        cycle_cells = cycle_cells[idx:] + cycle_cells[:idx]

    minus_cells = [0 if proposal[i][j] == 'epsilon' else proposal[i][j] for idx, (i, j) in enumerate(cycle_cells) if idx % 2 == 1]
    delta = min(minus_cells)
    print(f"Maximization: delta = {delta}")

    edge_deleted = False
    for idx, (i, j) in enumerate(cycle_cells):
        val = 0 if proposal[i][j] == 'epsilon' else proposal[i][j]
        if idx % 2 == 0:
            proposal[i][j] = val + delta
            if proposal[i][j] == 0:
                proposal[i][j] = 'epsilon'
        else:
            proposal[i][j] = val - delta
            if proposal[i][j] == 0 and not edge_deleted:
                print(f"Deleted edge: P{i+1}-C{j+1}")
                proposal[i][j] = 0
                edge_deleted = True
            elif proposal[i][j] == 0 and edge_deleted:
                proposal[i][j] = 'epsilon'
    return proposal

def test_connectivity_bfs(n, m, proposal):
    adj = get_graph(n, m, proposal)
    nodes = list(adj.keys())
    if not nodes: return True, []
    
    visited = set()
    components = []
    
    for node in nodes:
        if node not in visited:
            queue = deque([node])
            local_visited = set([node])
            
            while queue:
                u = queue.popleft()
                for v in adj[u]:
                    if v not in local_visited:
                        local_visited.add(v)
                        queue.append(v)
                        
            visited.update(local_visited)
            components.append(list(local_visited))
            
    if len(components) == 1:
        return True, components
        
    print(f"Graph not connected. Sub-graphs: {components}")
    return False, components

def modify_degenerate_graph(n, m, proposal, costs):
    while True:
        is_connected, components = test_connectivity_bfs(n, m, proposal)
        if is_connected: break
        
        comp1 = components[0]
        other_comps = [node for comp in components[1:] for node in comp]
        
        min_cost = float('inf')
        best_edge = None
        
        for u in comp1:
            for v in other_comps:
                if u.startswith('P') and v.startswith('C'):
                    i, j = int(u[1:])-1, int(v[1:])-1
                    if costs[i][j] < min_cost:
                        min_cost = costs[i][j]
                        best_edge = (i, j)
                elif u.startswith('C') and v.startswith('P'):
                    i, j = int(v[1:])-1, int(u[1:])-1
                    if costs[i][j] < min_cost:
                        min_cost = costs[i][j]
                        best_edge = (i, j)
                        
        if best_edge:
            i, j = best_edge
            proposal[i][j] = 'epsilon'
            print(f"Added epsilon to P{i+1}-C{j+1} to connect graph.")
            
    return proposal

def calculate_potentials(n, m, proposal, costs):
    u = [None] * n
    v = [None] * m
    u[0] = 0 
    
    adj = get_graph(n, m, proposal)
    queue = deque([('P', 0)])
    
    while queue:
        n_type, idx = queue.popleft()
        if n_type == 'P':
            for j in range(m):
                if (proposal[idx][j] == 'epsilon' or (isinstance(proposal[idx][j], (int, float)) and proposal[idx][j] > 0)) and v[j] is None:
                    v[j] = costs[idx][j] - u[idx]
                    queue.append(('C', j))
        else:
            for i in range(n):
                if (proposal[i][idx] == 'epsilon' or (isinstance(proposal[i][idx], (int, float)) and proposal[i][idx] > 0)) and u[i] is None:
                    u[i] = costs[i][idx] - v[idx]
                    queue.append(('P', i))
    return u, v

def detect_best_edge(n, m, costs, u, v, proposal):
    marginal_costs_matrix = [[None for _ in range(m)] for _ in range(n)]
    best_gain = 0
    edge = None
    
    for i in range(n):
        for j in range(m):
            if proposal[i][j] == 0:
                delta = costs[i][j] - (u[i] + v[j])
                marginal_costs_matrix[i][j] = delta
                if delta < best_gain:
                    best_gain = delta
                    edge = (i, j)
                    
    if edge:
        print(f"Best improving edge detected: P{edge[0]+1}-C{edge[1]+1} (Gain: {best_gain})")
    return edge, marginal_costs_matrix

def stepping_stone_method(n, m, costs, provisions, orders, proposal):
    iteration = 1
    last_added_edge = None
    while True:
        print(f"\n--- STEPPING-STONE ITERATION {iteration} ---")
        display_proposal(n, m, proposal, provisions, orders)
        print(f"Current Total Cost: {calculate_total_cost(n, m, costs, proposal)}")

        is_acyclic, cycle = test_acyclic_bfs(n, m, proposal)
        if not is_acyclic:
            proposal = maximize_transport_cycle(n, m, proposal, cycle, costs, last_added_edge)
            continue
            
        proposal = modify_degenerate_graph(n, m, proposal, costs)
        
        u, v = calculate_potentials(n, m, proposal, costs)
        display_potentials(u, v)
        display_potential_costs(n, m, u, v)
        
        best_edge, marginal_costs = detect_best_edge(n, m, costs, u, v, proposal)
        display_marginal_costs(n, m, marginal_costs)
        
        if best_edge:
            i, j = best_edge
            proposal[i][j] = 'epsilon'
            last_added_edge = (i, j)
            print(f"Adding edge P{i+1}-C{j+1} to the proposal.")
            iteration += 1
        else:
            print("\n--- OPTIMAL SOLUTION REACHED ---")
            display_proposal(n, m, proposal, provisions, orders)
            print(f"Minimal Transportation Cost: {calculate_total_cost(n, m, costs, proposal)}")
            break