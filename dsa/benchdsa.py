#!/usr/bin/env python3
"""
benchmark_dijkstra.py

Generates random graphs of increasing size, runs Dijkstra on each, measures time,
and plots Input Size (N) vs Time (T).

Note: uses the Graph and MinHeap from campus_dijkstra.py or copy-paste the classes here.
"""

import time
import random
import math
import matplotlib.pyplot as plt
from typing import List, Tuple

# Import Graph from campus_dijkstra.py if available in same folder.
# Alternatively, paste the Graph and MinHeap classes here.
try:
    from dsa import Graph
except Exception:
    # If the module isn't importable, raise an informative error.
    raise ImportError("Please ensure campus_dijkstra.py is in the same folder or paste Graph/MinHeap classes here.")

def generate_random_graph(n_nodes: int, avg_degree: int = 4, max_weight: float = 10.0) -> Graph:
    """
    Generate a random undirected weighted graph with n_nodes.
    avg_degree controls the expected average degree.
    Ensures connectivity by first creating a random spanning tree, then adding extra edges.
    """
    nodes = [f"N{i}" for i in range(n_nodes)]
    g = Graph()
    for node in nodes:
        g.add_node(node)

    # Ensure connectivity with a random spanning tree
    remaining = nodes.copy()
    random.shuffle(remaining)
    connected = [remaining.pop()]
    while remaining:
        a = random.choice(connected)
        b = remaining.pop()
        w = random.random() * max_weight + 0.1
        g.add_edge(a, b, w)
        connected.append(b)

    # Add extra edges to reach desired average degree (approx)
    target_edges = n_nodes * avg_degree // 2
    current_edges = sum(len(lst) for lst in g.adj.values()) // 2
    attempts = 0
    while current_edges < target_edges and attempts < n_nodes * avg_degree * 5:
        u, v = random.sample(nodes, 2)
        # avoid duplicating edges naively
        # check if u->v exists
        exists = any(nei == v for (nei, _) in g.adj[u])
        if not exists:
            w = random.random() * max_weight + 0.1
            g.add_edge(u, v, w)
            current_edges += 1
        attempts += 1

    return g

def time_dijkstra_on_graph(g: Graph, trials: int = 3) -> float:
    times = []
    nodes = list(g.adj.keys())
    for _ in range(trials):
        start, end = random.sample(nodes, 2)
        t0 = time.perf_counter()
        dist, path = g.dijkstra(start, end)
        t1 = time.perf_counter()
        times.append(t1 - t0)
    return sum(times) / len(times)

def benchmark(sizes: List[int], avg_degree: int = 4, trials_per_size: int = 3) -> List[Tuple[int, float]]:
    results = []
    for n in sizes:
        print(f"Generating graph with N={n} ...")
        g = generate_random_graph(n, avg_degree)
        print(f"Timing Dijkstra on N={n} ...")
        avg_time = time_dijkstra_on_graph(g, trials_per_size)
        print(f" N={n} avg time={avg_time:.6f}s")
        results.append((n, avg_time))
    return results

def plot_results(results: List[Tuple[int, float]], out_file: str = "dijkstra_benchmark.png"):
    xs = [r[0] for r in results]
    ys = [r[1] for r in results]

    plt.figure(figsize=(8,5))
    plt.plot(xs, ys, marker='o')
    plt.xlabel("Number of nodes (N)")
    plt.ylabel("Average time (seconds)")
    plt.title("Dijkstra runtime vs N (empirical)")
    plt.grid(True)
    plt.savefig(out_file)
    print(f"Plot saved to: {out_file}")
    plt.show()

if __name__ == "__main__":
    sizes = [10, 100, 500, 1000]   # modify as needed
    results = benchmark(sizes, avg_degree=4, trials_per_size=3)
    plot_results(results)
