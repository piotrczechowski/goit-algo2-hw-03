from collections import deque, defaultdict


graph = defaultdict(dict)


def add_edge(u, v, capacity):
    graph[u][v] = capacity
    if v not in graph or u not in graph[v]:
        graph[v][u] = 0  # residual edge with 0 capacity



edges = [
    # Terminal 1 to Warehouses
    ('Terminal 1', 'Warehouse 1', 25),
    ('Terminal 1', 'Warehouse 2', 20),
    ('Terminal 1', 'Warehouse 3', 15),

    # Terminal 2 to Warehouses
    ('Terminal 2', 'Warehouse 3', 15),
    ('Terminal 2', 'Warehouse 4', 30),
    ('Terminal 2', 'Warehouse 2', 10),

    # Warehouse 1 to Stores
    ('Warehouse 1', 'Store 1', 15),
    ('Warehouse 1', 'Store 2', 10),
    ('Warehouse 1', 'Store 3', 20),

    # Store 2 to Stores
    ('Store 2', 'Store 4', 15),
    ('Store 2', 'Store 5', 10),
    ('Store 2', 'Store 6', 25),

    # Store 3 to Stores
    ('Store 3', 'Store 7', 20),

    # Warehouse 3 to Stores
    ('Warehouse 3', 'Store 8', 15),
    ('Warehouse 3', 'Store 9', 10),

    # Warehouse 4 to Stores
    ('Warehouse 4', 'Store 10', 20),
    ('Warehouse 4', 'Store 11', 10),
    ('Warehouse 4', 'Store 12', 15),
    ('Warehouse 4', 'Store 13', 5),
    ('Warehouse 4', 'Store 14', 10),
]

for u, v, capacity in edges:
    add_edge(u, v, capacity)

# Edmonds-Karp algorithm
def bfs(source, sink, parent):
    visited = set()
    queue = deque([source])
    visited.add(source)
    while queue:
        u = queue.popleft()
        for v, capacity in graph[u].items():
            if v not in visited and capacity > 0:
                visited.add(v)
                parent[v] = u
                if v == sink:
                    return True
                queue.append(v)
    return False

def edmonds_karp(source, sink):
    parent = {}
    max_flow = 0
    while bfs(source, sink, parent):
       
        path_flow = float('inf')
        s = sink
        while s != source:
            path_flow = min(path_flow, graph[parent[s]][s])
            s = parent[s]
     
        v = sink
        while v != source:
            u = parent[v]
            graph[u][v] -= path_flow
            graph[v][u] += path_flow
            v = parent[v]
        max_flow += path_flow
    return max_flow

# Add super source and super sink to the graph

super_source = 'Super Source'
super_sink = 'Super Sink'

# Connect super source to terminals with infinite capacity
add_edge(super_source, 'Terminal 1', float('inf'))
add_edge(super_source, 'Terminal 2', float('inf'))

# Connect warehouses to super sink with infinite capacity
stores = [
    'Store 1', 'Store 2', 'Store 3', 'Store 4', 'Store 5', 'Store 6',
    'Store 7', 'Store 8', 'Store 9', 'Store 10', 'Store 11', 'Store 12', 'Store 13', 'Store 14'
]

for store in stores:
    add_edge(store, super_sink, float('inf'))

# Calculate maximum flow from super source to super sink
max_flow = edmonds_karp(super_source, super_sink)
print(f"Maximum flow from terminals to stores: {max_flow}")


original_capacities = {}
for u, v, capacity in edges:
    original_capacities[(u, v)] = capacity


original_capacities[(super_source, 'Terminal 1')] = float('inf')
original_capacities[(super_source, 'Terminal 2')] = float('inf')
for store in stores:
    original_capacities[(store, super_sink)] = float('inf')


flow_edges = {}
for u in graph:
    for v in graph[u]:
        if (u, v) in original_capacities:
            flow = original_capacities[(u, v)] - graph[u][v]
            flow_edges[(u, v)] = flow

# Function to get flows from terminals to stores

def get_flows_from_terminal_to_store(terminal):
    results = defaultdict(float)
    stack = [(terminal, float('inf'))]
    visited = set()
    while stack:
        node, flow = stack.pop()
        if node in stores:
            results[node] += flow
            continue
        for neigh in graph[node]:
            if (node, neigh) in flow_edges and flow_edges[(node, neigh)] > 0:
                edge_flow = flow_edges[(node, neigh)]
                min_flow = min(flow, edge_flow)
                stack.append((neigh, min_flow))
    return results

# Get flows from each terminal to stores
flows_terminal_1 = get_flows_from_terminal_to_store('Terminal 1')
flows_terminal_2 = get_flows_from_terminal_to_store('Terminal 2')

# Prepare the output DataFrame
import pandas as pd

rows = []
for store in stores:
    flow_t1 = flows_terminal_1.get(store, 0)
    flow_t2 = flows_terminal_2.get(store, 0)
    total_flow = flow_t1 + flow_t2
    rows.append({
        'Terminal': 'Terminal 1',
        'Store': store,
        'Actual Flow (units)': flow_t1
    })
    rows.append({
        'Terminal': 'Terminal 2',
        'Store': store,
        'Actual Flow (units)': flow_t2
    })

df = pd.DataFrame(rows)
print(df)


