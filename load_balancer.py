import random
import time

# --- 1. ROUND ROBIN ---
servers_rr = ["Server1", "Server2", "Server3"]
index = 0

def round_robin():
    global index
    server = servers_rr[index]
    index = (index + 1) % len(servers_rr)
    return server

# --- 2. WEIGHTED ROUND ROBIN ---
weighted_servers = [("Server1", 3), ("Server2", 1), ("Server3", 2)]
weighted_list = [name for name, weight in weighted_servers for _ in range(weight)]
w_index = 0

def weighted_round_robin():
    global w_index
    server = weighted_list[w_index]
    w_index = (w_index + 1) % len(weighted_list)
    return server

# --- 3. LEAST CONNECTIONS ---
connections = {"Server1": 0, "Server2": 0, "Server3": 0}

def least_connections():
    selected_server = min(connections, key=connections.get)
    connections[selected_server] += 1
    return selected_server

# --- RUN SIMULATIONS ---
def run_sim(name, func, iterations=20):
    print(f"\n--- {name} Simulation ---")
    results = {}
    for i in range(iterations):
        if name == "Least Connections" and i % 5 == 0 and i > 0:
            s = random.choice(list(connections.keys()))
            if connections[s] > 0: connections[s] -= 1
            
        srv = func()
        results[srv] = results.get(srv, 0) + 1
        print(f"Req {i+1}: {srv}")
    print(f"Final Distribution: {results}")

run_sim("Round Robin", round_robin)
run_sim("Weighted Round Robin", weighted_round_robin)
run_sim("Least Connections", least_connections)