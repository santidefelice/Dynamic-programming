"""
Homework 5 - Question 2: Global Freight Routing

Problem Modeling:
This problem maps to the All-Pairs Shortest Path problem (Floyd-Warshall algorithm).
- State: dp[k][i][j] = shortest path from i to j using nodes 0..k as intermediates
- Base case: dp[0][i][j] = edge weight if edge exists, 0 if i==j, infinity otherwise
- State transition: dp[k][i][j] = min(dp[k-1][i][j], dp[k-1][i][k] + dp[k-1][k][j])

Complexity Analysis:
- Time: O(V^3) where V = number of vertices (distribution centers)
- Space: O(V^2) with space optimization
"""

def floyd_warshall(graph):
    """
    Compute shortest paths between all pairs of nodes using Floyd-Warshall algorithm.
    Also detects negative cycles.
    
    Args:
        graph: Adjacency matrix representation
               graph[i][j] = cost from node i to node j
               Use float('inf') for no direct route
               0 for self-loops
    
    Returns:
        dist: Matrix of shortest distances between all pairs
        has_negative_cycle: Boolean indicating if negative cycle exists
    """
    n = len(graph)
    
    # Initialize distance matrix
    dist = [[float('inf')] * n for _ in range(n)]
    
    # Initialize base cases
    for i in range(n):
        dist[i][i] = 0  # Distance to self is 0
        for j in range(n):
            if graph[i][j] != float('inf'):
                dist[i][j] = graph[i][j]
    
    # Floyd-Warshall algorithm
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] != float('inf') and dist[k][j] != float('inf'):
                    if dist[i][j] > dist[i][k] + dist[k][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]
    
    # Detect negative cycles
    # If we can still improve distances after n iterations, negative cycle exists
    has_negative_cycle = False
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] != float('inf') and dist[k][j] != float('inf'):
                    if dist[i][j] > dist[i][k] + dist[k][j]:
                        has_negative_cycle = True
                        break
            if has_negative_cycle:
                break
        if has_negative_cycle:
            break
    
    return dist, has_negative_cycle


def print_distance_matrix(dist, node_names=None):
    """Helper function to print distance matrix nicely."""
    n = len(dist)
    if node_names is None:
        node_names = [f"Node {i}" for i in range(n)]
    
    print("\nShortest Distance Matrix:")
    print(f"{'From\\To':<12}", end="")
    for j in range(n):
        print(f"{node_names[j]:<12}", end="")
    print()
    
    for i in range(n):
        print(f"{node_names[i]:<12}", end="")
        for j in range(n):
            if dist[i][j] == float('inf'):
                print(f"{'∞':<12}", end="")
            else:
                print(f"{dist[i][j]:<12.2f}", end="")
        print()


def main():
    print("=" * 70)
    print("Question 2: Global Freight Routing (All-Pairs Shortest Path)")
    print("=" * 70)
    
    # Test Case 1: Basic graph without negative cycles
    print("\n--- Test Case 1: Basic graph (no negative cycles) ---")
    INF = float('inf')
    graph1 = [
        [0, 5, INF, 10],
        [INF, 0, 3, INF],
        [INF, INF, 0, 1],
        [INF, INF, INF, 0]
    ]
    node_names1 = ["NYC", "LA", "Chicago", "Miami"]
    
    print("Graph (adjacency matrix):")
    print(f"{'From\\To':<12}", end="")
    for j in range(len(node_names1)):
        print(f"{node_names1[j]:<12}", end="")
    print()
    for i in range(len(graph1)):
        print(f"{node_names1[i]:<12}", end="")
        for j in range(len(graph1[i])):
            if graph1[i][j] == INF:
                print(f"{'∞':<12}", end="")
            else:
                print(f"{graph1[i][j]:<12.2f}", end="")
        print()
    
    dist1, has_cycle1 = floyd_warshall(graph1)
    print_distance_matrix(dist1, node_names1)
    print(f"Has negative cycle: {has_cycle1}")
    
    # Test Case 2: Graph with negative edges but no negative cycle
    print("\n--- Test Case 2: Graph with negative edges (no negative cycle) ---")
    graph2 = [
        [0, 1, 4, INF],
        [INF, 0, -3, 2],
        [INF, INF, 0, INF],
        [INF, INF, 5, 0]
    ]
    node_names2 = ["DC1", "DC2", "DC3", "DC4"]
    
    print("Graph (adjacency matrix):")
    print(f"{'From\\To':<12}", end="")
    for j in range(len(node_names2)):
        print(f"{node_names2[j]:<12}", end="")
    print()
    for i in range(len(graph2)):
        print(f"{node_names2[i]:<12}", end="")
        for j in range(len(graph2[i])):
            if graph2[i][j] == INF:
                print(f"{'∞':<12}", end="")
            else:
                print(f"{graph2[i][j]:<12.2f}", end="")
        print()
    
    dist2, has_cycle2 = floyd_warshall(graph2)
    print_distance_matrix(dist2, node_names2)
    print(f"Has negative cycle: {has_cycle2}")
    
    # Test Case 3: Graph with negative cycle
    print("\n--- Test Case 3: Graph with negative cycle ---")
    graph3 = [
        [0, 1, INF, INF],
        [INF, 0, -3, INF],
        [INF, INF, 0, 2],
        [INF, -5, INF, 0]  # Creates negative cycle: 1->2->3->1 (cost: -3+2-5=-6)
    ]
    node_names3 = ["A", "B", "C", "D"]
    
    print("Graph (adjacency matrix):")
    print(f"{'From\\To':<12}", end="")
    for j in range(len(node_names3)):
        print(f"{node_names3[j]:<12}", end="")
    print()
    for i in range(len(graph3)):
        print(f"{node_names3[i]:<12}", end="")
        for j in range(len(graph3[i])):
            if graph3[i][j] == INF:
                print(f"{'∞':<12}", end="")
            else:
                print(f"{graph3[i][j]:<12.2f}", end="")
        print()
    
    dist3, has_cycle3 = floyd_warshall(graph3)
    print_distance_matrix(dist3, node_names3)
    print(f"Has negative cycle: {has_cycle3}")
    if has_cycle3:
        print("WARNING: Negative cycle detected! Infinite profit loop exists.")
    
    # Test Case 4: Edge case - single node
    print("\n--- Test Case 4: Edge case - single distribution center ---")
    graph4 = [[0]]
    node_names4 = ["Single"]
    dist4, has_cycle4 = floyd_warshall(graph4)
    print_distance_matrix(dist4, node_names4)
    print(f"Has negative cycle: {has_cycle4}")
    
    # Test Case 5: Edge case - disconnected graph
    print("\n--- Test Case 5: Edge case - disconnected centers ---")
    graph5 = [
        [0, INF, INF],
        [INF, 0, INF],
        [INF, INF, 0]
    ]
    node_names5 = ["X", "Y", "Z"]
    dist5, has_cycle5 = floyd_warshall(graph5)
    print_distance_matrix(dist5, node_names5)
    print(f"Has negative cycle: {has_cycle5}")
    
    # Test Case 6: Complex graph with discounts
    print("\n--- Test Case 6: Complex graph with discount routes ---")
    graph6 = [
        [0, 10, INF, 20, INF],
        [INF, 0, 5, INF, INF],
        [INF, INF, 0, -2, 8],
        [INF, INF, INF, 0, 15],
        [INF, INF, INF, INF, 0]
    ]
    node_names6 = ["Tokyo", "Seoul", "Shanghai", "Singapore", "Bangkok"]
    dist6, has_cycle6 = floyd_warshall(graph6)
    print_distance_matrix(dist6, node_names6)
    print(f"Has negative cycle: {has_cycle6}")


if __name__ == "__main__":
    main()

