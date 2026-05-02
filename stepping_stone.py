from collections import deque
from utils import (
    display_proposal, display_potentials,
    display_marginal_costs, display_potential_costs,
    display_subgraphs,
)
from algorithms import calculate_total_cost


def get_graph(n, m, proposal):
    adj = {f"P{i+1}": [] for i in range(n)}
    for j in range(m):
        adj[f"C{j+1}"] = []

    for i in range(n):
        for j in range(m):
            v = proposal[i][j]
            if v == 'epsilon' or (isinstance(v, (int, float)) and v > 0):
                pi, cj = f"P{i+1}", f"C{j+1}"
                adj[pi].append(cj)
                adj[cj].append(pi)
    return adj


def test_acyclic_bfs(n, m, proposal):
    # détection de cycle par BFS : un sommet déjà connu (et différent du parent direct) ferme un cycle
    adj = get_graph(n, m, proposal)
    visited = set()

    for start_node in adj:
        if start_node in visited:
            continue
        queue = deque([start_node])
        parent_map = {start_node: None}

        while queue:
            u = queue.popleft()
            visited.add(u)

            for v in adj[u]:
                if v == parent_map[u]:
                    continue
                if v in parent_map:
                    # on remonte les chemins de u et v jusqu'à leur ancêtre commun
                    path_u = []
                    curr = u
                    while curr is not None:
                        path_u.append(curr)
                        curr = parent_map[curr]
                    path_v = []
                    curr = v
                    while curr is not None:
                        path_v.append(curr)
                        curr = parent_map[curr]

                    set_v = set(path_v)
                    lca = None
                    for node in path_u:
                        if node in set_v:
                            lca = node
                            break

                    cycle_u = []
                    for node in path_u:
                        cycle_u.append(node)
                        if node == lca:
                            break
                    cycle_v = []
                    for node in path_v:
                        if node == lca:
                            break
                        cycle_v.append(node)

                    cycle = list(reversed(cycle_u)) + cycle_v + [lca]
                    return False, cycle

                parent_map[v] = u
                queue.append(v)
    return True, None


def maximize_transport_cycle(n, m, proposal, cycle, costs, last_added_edge=None):
    cycle_cells = []
    for k in range(len(cycle) - 1):
        u, v = cycle[k], cycle[k + 1]
        if u.startswith('P'):
            i, j = int(u[1:]) - 1, int(v[1:]) - 1
        else:
            i, j = int(v[1:]) - 1, int(u[1:]) - 1
        cycle_cells.append((i, j))

    # on met l'arête qu'on vient d'ajouter en premier (signe +)
    if last_added_edge and last_added_edge in cycle_cells:
        idx = cycle_cells.index(last_added_edge)
        cycle_cells = cycle_cells[idx:] + cycle_cells[:idx]

    print("--- TRANSPORT MAXIMIZATION ON CYCLE ---")
    print("  Cycle: " + " -> ".join(cycle))
    print("  Sign assignment along the cycle:")
    minus_cells = []
    for idx, (i, j) in enumerate(cycle_cells):
        sign = '+' if idx % 2 == 0 else '-'
        val = 0 if proposal[i][j] == 'epsilon' else proposal[i][j]
        display_val = 'epsilon' if proposal[i][j] == 'epsilon' else val
        print(f"    {sign} P{i+1}-C{j+1} (current = {display_val})")
        if sign == '-':
            minus_cells.append(val)

    delta = min(minus_cells)
    print(f"  delta = min of '-' cells = {delta}")

    # +delta sur les + et -delta sur les -
    edge_deleted = False
    for idx, (i, j) in enumerate(cycle_cells):
        val = 0 if proposal[i][j] == 'epsilon' else proposal[i][j]
        if idx % 2 == 0:
            new_val = val + delta
            proposal[i][j] = new_val if new_val > 0 else 'epsilon'
        else:
            new_val = val - delta
            if new_val == 0 and not edge_deleted:
                proposal[i][j] = 0
                print(f"  Deleted edge: P{i+1}-C{j+1}")
                edge_deleted = True
            elif new_val == 0:
                proposal[i][j] = 'epsilon'
            else:
                proposal[i][j] = new_val
    print()
    return proposal


def test_connectivity_bfs(n, m, proposal):
    adj = get_graph(n, m, proposal)
    nodes = list(adj.keys())
    visited = set()
    components = []

    for node in nodes:
        if node in visited:
            continue
        queue = deque([node])
        local = set([node])
        while queue:
            u = queue.popleft()
            for v in adj[u]:
                if v not in local:
                    local.add(v)
                    queue.append(v)
        visited.update(local)
        components.append(list(local))

    return len(components) == 1, components


def modify_degenerate_graph(n, m, proposal, costs):
    while True:
        is_connected, components = test_connectivity_bfs(n, m, proposal)
        if is_connected:
            return proposal

        print("--- GRAPH NOT CONNECTED ---")
        display_subgraphs(components)

        # on cherche l'arête de plus faible coût qui relie deux composantes différentes
        candidates = []
        for i in range(n):
            for j in range(m):
                v = proposal[i][j]
                if v == 'epsilon' or (isinstance(v, (int, float)) and v > 0):
                    continue
                pi, cj = f"P{i+1}", f"C{j+1}"
                comp_p = None
                comp_c = None
                for k, c in enumerate(components):
                    if pi in c:
                        comp_p = k
                    if cj in c:
                        comp_c = k
                if comp_p is not None and comp_c is not None and comp_p != comp_c:
                    candidates.append((costs[i][j], i, j))

        if not candidates:
            return proposal

        candidates.sort()
        _, i, j = candidates[0]
        proposal[i][j] = 'epsilon'
        print(f"Added epsilon edge P{i+1}-C{j+1} (cost {costs[i][j]}) to connect graph.\n")


def make_tree(n, m, proposal, costs, last_added_edge=None):
    # on résout les cycles puis on rajoute des epsilon pour rendre le graphe connexe
    while True:
        is_acyclic, cycle = test_acyclic_bfs(n, m, proposal)
        if is_acyclic:
            break
        proposal = maximize_transport_cycle(n, m, proposal, cycle, costs, last_added_edge)
        last_added_edge = None

    proposal = modify_degenerate_graph(n, m, proposal, costs)
    return proposal


def calculate_potentials(n, m, proposal, costs):
    # u_i + v_j = a_ij sur les cases utilisées, on fixe u_0 = 0
    u = [None] * n
    v = [None] * m
    u[0] = 0

    queue = deque([('P', 0)])
    while queue:
        node_type, idx = queue.popleft()
        if node_type == 'P':
            for j in range(m):
                cell = proposal[idx][j]
                used = cell == 'epsilon' or (isinstance(cell, (int, float)) and cell > 0)
                if used and v[j] is None:
                    v[j] = costs[idx][j] - u[idx]
                    queue.append(('C', j))
        else:
            for i in range(n):
                cell = proposal[i][idx]
                used = cell == 'epsilon' or (isinstance(cell, (int, float)) and cell > 0)
                if used and u[i] is None:
                    u[i] = costs[i][idx] - v[idx]
                    queue.append(('P', i))
    return u, v


def detect_best_edge(n, m, costs, u, v, proposal):
    # coût marginal = a_ij - (u_i + v_j) sur les cases vides
    marginal = [[None for _ in range(m)] for _ in range(n)]
    best_gain = 0
    edge = None

    for i in range(n):
        for j in range(m):
            cell = proposal[i][j]
            if cell == 'epsilon' or (isinstance(cell, (int, float)) and cell > 0):
                continue
            if u[i] is None or v[j] is None:
                continue
            delta = costs[i][j] - (u[i] + v[j])
            marginal[i][j] = delta
            if delta < best_gain:
                best_gain = delta
                edge = (i, j)

    return edge, marginal, best_gain


def stepping_stone_method(n, m, costs, provisions, orders, proposal):
    iteration = 1
    last_added_edge = None

    while True:
        print(f"\n--- STEPPING-STONE ITERATION {iteration} ---")

        display_proposal(n, m, proposal, provisions, orders)
        print(f"Total transport cost = {calculate_total_cost(n, m, costs, proposal)}\n")

        proposal = make_tree(n, m, proposal, costs, last_added_edge)
        last_added_edge = None

        u, v = calculate_potentials(n, m, proposal, costs)
        display_potentials(u, v)
        display_potential_costs(n, m, u, v)

        edge, marginal, best_gain = detect_best_edge(n, m, costs, u, v, proposal)
        display_marginal_costs(n, m, marginal)

        if edge is None:
            print("All marginal costs are >= 0 : OPTIMAL SOLUTION REACHED\n")
            break

        i, j = edge
        print(f"Best improving edge: P{i+1}-C{j+1} (marginal cost = {best_gain})")
        print(f"Adding edge P{i+1}-C{j+1} as epsilon to the proposal.\n")
        proposal[i][j] = 'epsilon'
        last_added_edge = (i, j)
        iteration += 1

    print("--- FINAL OPTIMAL PROPOSAL ---")
    display_proposal(n, m, proposal, provisions, orders)
    print(f"Minimal transportation cost = {calculate_total_cost(n, m, costs, proposal)}")
    return proposal
