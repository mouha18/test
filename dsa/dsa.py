#!/usr/bin/env python3

import math
from typing import Any, Dict, List, Tuple, Optional
import matplotlib.pyplot as plt
import matplotlib.animation as animation

########################################################
# MIN HEAP
########################################################

class MinHeap:
    def __init__(self):
        self.heap: List[Tuple[float, Any]] = []
        self.pos: Dict[Any, int] = {}

    def _swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
        self.pos[self.heap[i][1]] = i
        self.pos[self.heap[j][1]] = j

    def _sift_up(self, idx):
        while idx > 0:
            parent = (idx - 1) // 2
            if self.heap[idx][0] < self.heap[parent][0]:
                self._swap(idx, parent)
                idx = parent
            else:
                break

    def _sift_down(self, idx):
        n = len(self.heap)
        while True:
            left = 2*idx+1
            right = 2*idx+2
            smallest = idx
            if left < n and self.heap[left][0] < self.heap[smallest][0]:
                smallest = left
            if right < n and self.heap[right][0] < self.heap[smallest][0]:
                smallest = right
            if smallest != idx:
                self._swap(idx, smallest)
                idx = smallest
            else:
                break

    def push(self, key, value):
        if value in self.pos:
            idx = self.pos[value]
            if key < self.heap[idx][0]:
                self.decrease_key(value, key)
            return
        
        self.heap.append((key, value))
        self.pos[value] = len(self.heap) - 1
        self._sift_up(len(self.heap) - 1)

    def pop(self):
        if not self.heap:
            raise IndexError("pop from empty heap")
        root = self.heap[0]
        last = self.heap.pop()
        del self.pos[root[1]]
        if self.heap:
            self.heap[0] = last
            self.pos[last[1]] = 0
            self._sift_down(0)
        return root

    def decrease_key(self, value, new_key):
        if value not in self.pos:
            self.push(new_key, value)
            return
        idx = self.pos[value]
        old_key, _ = self.heap[idx]
        if new_key >= old_key:
            return
        self.heap[idx] = (new_key, value)
        self._sift_up(idx)

    def is_empty(self):
        return len(self.heap) == 0


########################################################
# GRAPH + DIJKSTRA
########################################################

class Graph:
    def __init__(self):
        self.adj: Dict[Any, List[Tuple[Any, float]]] = {}

    def add_node(self, node):
        if node not in self.adj:
            self.adj[node] = []

    def add_edge(self, u, v, w=1.0, bidirectional=True):
        self.add_node(u)
        self.add_node(v)
        self.adj[u].append((v, w))
        if bidirectional:
            self.adj[v].append((u, w))

    def dijkstra(self, start, end):
        if start not in self.adj or end not in self.adj:
            return None, []
        
        dist = {node: math.inf for node in self.adj}
        prev = {node: None for node in self.adj}
        visited = {node: False for node in self.adj}

        heap = MinHeap()
        dist[start] = 0
        heap.push(0, start)

        while not heap.is_empty():
            d_u, u = heap.pop()
            if visited[u]:
                continue
            visited[u] = True

            if u == end:
                break

            for v, w in self.adj[u]:
                if visited[v]:
                    continue
                alt = d_u + w
                if alt < dist[v]:
                    dist[v] = alt
                    prev[v] = u
                    heap.push(alt, v)

        if dist[end] == math.inf:
            return None, []

        # reconstruct path
        path = []
        cur = end
        while cur is not None:
            path.append(cur)
            cur = prev[cur]
        return dist[end], path[::-1]


########################################################
# FIXED + CLEAN DAUST CAMPUS MAP
########################################################

def Daust_campus():
    g = Graph()

    # MAIN ENTRANCE ZONE
    g.add_edge("Entrance", "Kitchen Entrance", 3.9)
    g.add_edge("Entrance", "Guards Post", 2.0)
    g.add_edge("Kitchen Entrance", "Kitchens",9.0)

    # HALL ZONE
    g.add_edge("Kitchen Entrance", "Hall Entrance",3.0)
    g.add_edge("Hall Entrance", "Hall", 1.5)
    g.add_edge("Hall", "Hall Exit",2.0)

    # EXIT & ADMIN ZONE
    g.add_edge("Hall Exit", "Cafeteria Fridge",0.5)
    g.add_edge("Hall Exit", "Accountant Office", 4.0)
    g.add_edge("Hall Exit", "Admin Toilet Floor0", 2.0)
    g.add_edge("Hall Exit", "Printer",5.0)
    g.add_edge("Hall Exit", "Admin Building Exit",1.5)

    # ADMIN FIRST FLOOR
    g.add_edge("Hall Exit", "Admin Stairs Floor1",6.0)
    g.add_edge("Admin Stairs Floor1", "Miss Bangoura Office",1.0)
    g.add_edge("Miss Bangoura Office", "Dr Sidy Ndao Office",1.0)
    g.add_edge("Admin Stairs Floor1", "Terrace Floor1",2.5)
    g.add_edge("Admin Stairs Floor1", "Miss Diop Office",4.0)
    g.add_edge("Admin Stairs Floor1", "Miss Djamila Office",5.0)
    g.add_edge("Admin Stairs Floor1", "Dr Diop & Mr Gueye Office",6.0)
    g.add_edge("Admin Stairs Floor1", "Admin Toilet Floor1",3.0)
    g.add_edge("Admin Stairs Floor1", "Admin Stairs Floor2",6.0)

    # ADMIN SECOND FLOOR
    g.add_edge("Admin Stairs Floor2", "Terrace Floor2",5.0)

    # CENTRAL HUB ZONE
    g.add_edge("Hall Entrance", "Central Hub",6.0)
    g.add_edge("Admin Building Exit", "Central Hub",8.0)

    # LAB + LH ZONE
    g.add_edge("Central Hub", "LH01", 7.0)
    g.add_edge("Central Hub", "Owen Lab Entrance",9.0)
    g.add_edge("Central Hub", "Owen Lab Exit",14.0)
    g.add_edge("Central Hub", "LH Stairs Floor0",10.0)
    g.add_edge("Central Hub", "Prince's Office",11.0)
    g.add_edge("Central Hub", "LB Stairs Floor0",15.0)

    g.add_edge("Owen Lab Entrance", "Owen Lab Exit",12.0)
    g.add_edge("Owen Lab Exit", "Cafeteria",8.0)
    g.add_edge("Cafeteria", "Coconuts Palace",10.0)
    g.add_edge("Coconuts Palace", "Guards Post",2.0)

    # LH BUILDING FLOORS
    g.add_edge("LH Stairs Floor0", "LH11",2.0)
    g.add_edge("LH Stairs Floor0", "LH12",7.0)
    g.add_edge("LH Stairs Floor0", "LH Toilet Floor0",9.0)
    g.add_edge("LH Stairs Floor0", "LH Stairs Floor1",0.5)

    g.add_edge("LH Stairs Floor1", "LH21",2.0)
    g.add_edge("LH Stairs Floor1", "LH22",7.0)
    g.add_edge("LH Stairs Floor1", "English Dept Office",12.0)
    g.add_edge("LH Stairs Floor1", "Ismaila Seck Office",13.0)

    # LB BUILDINGS FLOORS
    g.add_edge("LB Stairs Floor0", "LB11",6.0)
    g.add_edge("LB11", "LB Stairs Floor1",0.5)
    g.add_edge("LB Stairs Floor0", "LB Stairs Floor1",0.5)
    g.add_edge("LB Stairs Floor1", "LB21",6.0)

    return g

########################################################
# COORDINATES FOR VISUALIZATION
########################################################

def daust_positions():
    
    return {
        # LEVEL 0: ROOT - Entrance (top center)
        "Entrance": (0, 20),
        
        # LEVEL 1: Direct children of Entrance (spread left and right)
        "Kitchen Entrance": (-3, 18),
        "Guards Post": (3, 18),
        
        # LEVEL 2: Kitchen path (left branch)
        "Kitchens": (-5, 16),
        "Hall Entrance": (-1, 16),
        
        # LEVEL 3: Hall path (center branch)
        "Hall": (1, 14),
        "Hall Exit": (3, 14),
        
        # LEVEL 4: Hall Exit children (major hub with many connections)
        # Left side children
        "Admin Stairs Floor1": (-2, 12),
        "Cafeteria Fridge": (0, 12),
        # Right side children
        "Accountant Office": (4, 12),
        "Admin Toilet Floor0": (6, 12),
        "Printer": (8, 12),
        "Admin Building Exit": (10, 12),
        "LB Stairs Floor0": (12, 12),
        
        # LEVEL 5: Admin Stairs Floor1 children (left branch - many offices)
        "Miss Bangoura Office": (-6, 10),
        "Terrace Floor1": (-4, 10),
        "Miss Diop Office": (-2, 10),
        "Miss Djamila Office": (0, 10),
        "Dr Diop & Mr Gueye Office": (2, 10),
        "Admin Toilet Floor1": (4, 10),
        "Admin Stairs Floor2": (6, 10),
        
        # LEVEL 5: Dr Sidy Ndao Office (child of Miss Bangoura)
        "Dr Sidy Ndao Office": (-7, 8),
        
        # LEVEL 5: Admin Stairs Floor2 children (right branch)
        "Terrace Floor2": (10, 8),
        
        # LEVEL 5: Central Hub (from Hall Entrance and Admin Building Exit)
        "Central Hub": (14, 15),
        
        # LEVEL 6: Central Hub children (major hub with 4 connections)
        # Left side
        "LH Stairs Floor0": (6, 8),
        "LB Stairs Floor0": (12, 12),
        "Owen Lab Entrance": (8, 8),
        # Right side
        "LH01": (12, 8),
        "Prince's Office": (14, 8),
        
        # LEVEL 7: Owen Lab path (center-right branch)
        "Owen Lab Exit": (9, 6),
        
        # LEVEL 8: Owen Lab Exit children
        "Cafeteria": (8, 4),
        "Coconuts Palace": (10, 4),
        
        "LB11": (12, 6),
        "LB Stairs Floor1": (13, 4),
        "LB21": (15, 4),
        # LEVEL 9: Coconuts Palace to Guards Post (loop back)
        # (Guards Post already positioned at level 1)
        
        # LEVEL 7: LH Stairs Floor0 children (left branch - 4 connections)
        "LH11": (4, 6),
        "LH12": (5, 6),
        "LH Toilet Floor0": (6, 6),
        "LH Stairs Floor1": (7, 6),
        
        # LEVEL 8: LH Stairs Floor1 children (left branch - 4 connections)
        "LH21": (3, 4),
        "LH22": (4, 4),
        "English Dept Office": (5, 4),
        "Ismaila Seck Office": (6, 4),
    }


########################################################
# VISUALIZATION + ANIMATION
########################################################

def visualize_graph_static(graph, positions):
    """Display the complete campus graph with all edges and nodes."""
    fig, ax = plt.subplots(figsize=(16, 12))
    
    # Draw all edges
    for u in graph.adj:
        for v, w in graph.adj[u]:
            if u < v:  # Avoid drawing edges twice
                x1, y1 = positions[u]
                x2, y2 = positions[v]
                ax.plot([x1, x2], [y1, y2], color="gray", linewidth=1.5, alpha=0.6, zorder=1)
                
                # Add weight label at midpoint
                mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
                ax.text(mid_x, mid_y, f"{w:.1f}", fontsize=7, ha="center", 
                       bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.7))
    
    # Draw all nodes
    for node, (x, y) in positions.items():
        ax.scatter(x, y, s=400, color="lightblue", edgecolor="darkblue", linewidth=2, zorder=3)
        # Wrap long node names
        label = node.replace(" ", "\n")
        ax.text(x, y, label, fontsize=7, ha="center", va="center", weight="bold", zorder=4)
    
    ax.set_xlim(-8, 16)
    ax.set_ylim(2, 22)
    ax.set_aspect("equal")
    ax.axis("off")
    plt.title("DAUST Campus Map - Complete Graph", fontsize=16, weight="bold", pad=20)
    plt.tight_layout()
    plt.show()


def visualize_shortest_path(graph, positions, path):
    """Display the shortest path with animation."""
    fig, ax = plt.subplots(figsize=(16, 12))

    # Draw all edges in light gray
    for u in graph.adj:
        for v, w in graph.adj[u]:
            if u < v:
                x1, y1 = positions[u]
                x2, y2 = positions[v]
                ax.plot([x1, x2], [y1, y2], color="lightgray", linewidth=1, alpha=0.4, zorder=1)

    # Draw all nodes
    for node, (x, y) in positions.items():
        color = "lightcoral" if node in path else "lightblue"
        ax.scatter(x, y, s=400, color=color, edgecolor="darkblue", linewidth=2, zorder=3)
        label = node.replace(" ", "\n")
        ax.text(x, y, label, fontsize=7, ha="center", va="center", weight="bold", zorder=4)

    # Highlight path edges
    path_edges = list(zip(path, path[1:]))
    for u, v in path_edges:
        x1, y1 = positions[u]
        x2, y2 = positions[v]
        ax.plot([x1, x2], [y1, y2], color="green", linewidth=3, zorder=2)

    # Animation frames
    x_frames, y_frames = [], []
    for u, v in path_edges:
        x1, y1 = positions[u]
        x2, y2 = positions[v]
        for t in range(50):
            alpha = t / 50
            x_frames.append(x1 + alpha * (x2 - x1))
            y_frames.append(y1 + alpha * (y2 - y1))

    walker, = ax.plot([], [], "o", color="red", markersize=15, zorder=5, label="Current Position")
    path_line, = ax.plot([], [], color="darkgreen", linewidth=5, alpha=0.7, zorder=2, label="Path Traveled")

    def update(i):
        walker.set_data([x_frames[i]], [y_frames[i]])
        path_line.set_data(x_frames[:i], y_frames[:i])
        return walker, path_line

    anim = animation.FuncAnimation(fig, update, frames=len(x_frames), interval=30, blit=False)
    
    ax.set_xlim(-8, 16)
    ax.set_ylim(2, 22)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.legend(loc="upper left", fontsize=10)
    
    plt.title(f"DAUST Campus Shortest Path Animation\nPath: {' → '.join(path)}", 
             fontsize=14, weight="bold", pad=20)
    plt.tight_layout()
    plt.show()


########################################################
# CLI
########################################################

def main_cli():
    g = Daust_campus()
    positions = daust_positions()
    
    print("=" * 60)
    print("DAUST CAMPUS NAVIGATION SYSTEM")
    print("=" * 60)
    print("\nAvailable Locations:")
    nodes = sorted(g.adj.keys())
    for i, n in enumerate(nodes, 1):
        print(f"  {i:2d}. {n}")
    
    print("\n" + "=" * 60)
    print("OPTIONS:")
    print("  1. View Complete Campus Map")
    print("  2. Find Shortest Path Between Two Locations")
    print("  3. Exit")
    print("=" * 60)
    
    choice = input("\nSelect option (1-3): ").strip()
    
    if choice == "1":
        print("\nGenerating complete campus map...")
        visualize_graph_static(g, positions)
    
    elif choice == "2":
        print("\nEnter start and end nodes EXACTLY as shown above.")
        start = input("Start location: ").strip()
        end = input("End location: ").strip()
        
        if start not in g.adj:
            print(f"Error: '{start}' not found in campus map.")
            return
        if end not in g.adj:
            print(f"Error: '{end}' not found in campus map.")
            return
        
        dist, path = g.dijkstra(start, end)
        
        if dist is None:
            print("No path found between these locations.")
            return
        
        print(f"\n{'=' * 60}")
        print(f"Shortest Distance: {dist:.1f} units")
        print(f"Path ({len(path)} stops):")
        print(" → ".join(path))
        print(f"{'=' * 60}\n")
        
        visualize_shortest_path(g, positions, path)
    
    elif choice == "3":
        print("Exiting...")
    else:
        print("Invalid option. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main_cli()
