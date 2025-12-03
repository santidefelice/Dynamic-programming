# Homework 5 - Dynamic Programming Solutions Report

**Author:** [Your Name]  
**Date:** [Current Date]

---

## Overview

This report presents solutions to three dynamic programming problems:
1. Warehouse Inventory Optimization
2. Global Freight Routing
3. Versioned Document Sync

Each solution includes problem modeling, state definition, base cases, state transition formulas, implementation, and complexity analysis.

---

## Question 1: Warehouse Inventory Optimization

### Problem Description
Maximize profit (revenue - cost) by selecting items to purchase, given:
- Each item has: cost, revenue, and weight
- Warehouse capacity constraint: W
- Optional budget constraint: C
- Items can be purchased multiple times (unbounded)

### Classic DP Problem Mapping
This problem maps to the **Unbounded Knapsack Problem** variant, where we can select items multiple times.

### Dynamic Programming Analysis

#### State Definition
- **Without budget constraint:** `dp[w]` = maximum profit achievable using weight exactly `w`
- **With budget constraint:** `dp[w][c]` = maximum profit achievable using weight `w` and cost `c`

#### Base Cases
- `dp[0] = 0` (no weight, no profit)
- `dp[0][0] = 0` (no weight, no cost, no profit)
- All other states initialized to `-infinity` (unreachable states)

#### State Transition Formula

**Without budget constraint:**
```
dp[w] = max(dp[w], dp[w - weight[i]] + profit[i]) for all items i
where profit[i] = revenue[i] - cost[i]
```

**With budget constraint:**
```
dp[w][c] = max(dp[w][c], dp[w - weight[i]][c - cost[i]] + profit[i]) 
for all items i where w >= weight[i] and c >= cost[i]
```

#### Algorithm Strategy
1. Initialize DP table with base cases
2. For each weight (and cost if budget exists), try adding each item
3. Track maximum profit across all states
4. Optionally reconstruct solution to show which items were selected

#### Complexity Analysis
- **Time Complexity:** 
  - Without budget: O(n × W) where n = number of items, W = capacity
  - With budget: O(n × W × C) where C = budget limit
- **Space Complexity:** 
  - Without budget: O(W)
  - With budget: O(W × C)

#### Implementation Notes
- Used space-optimized DP approach
- Handles edge cases: items too heavy, negative profit items, empty capacity
- Solution reconstruction tracks item counts for verification

---

## Question 2: Global Freight Routing

### Problem Description
Find shortest shipping costs between all pairs of distribution centers, considering:
- Direct routes may not exist (cost = ∞)
- Routes may have discounts (negative costs)
- Detect negative cycles (infinite profit loops)

### Classic DP Problem Mapping
This problem maps to the **All-Pairs Shortest Path Problem**, solved using the **Floyd-Warshall Algorithm**.

### Dynamic Programming Analysis

#### State Definition
`dp[k][i][j]` = shortest path from node `i` to node `j` using nodes `0..k` as intermediate nodes

With space optimization: `dist[i][j]` = shortest distance from `i` to `j` after considering all intermediate nodes.

#### Base Cases
```
dist[i][i] = 0                    (distance to self is 0)
dist[i][j] = graph[i][j]          (direct edge cost if exists)
dist[i][j] = ∞                    (no direct route)
```

#### State Transition Formula
```
dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
for all intermediate nodes k
```

This considers: "Can we get from i to j faster by going through k?"

#### Negative Cycle Detection
After running Floyd-Warshall, check if distances can still be improved:
```
If dist[i][j] > dist[i][k] + dist[k][j] for any i, j, k:
    Negative cycle exists
```

#### Algorithm Strategy
1. Initialize distance matrix with direct edge costs
2. For each intermediate node k:
   - For each pair (i, j):
     - Update dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
3. After n iterations, check for negative cycles
4. Return distance matrix and negative cycle flag

#### Complexity Analysis
- **Time Complexity:** O(V³) where V = number of vertices (distribution centers)
- **Space Complexity:** O(V²) for distance matrix

#### Implementation Notes
- Handles disconnected graphs (∞ distances)
- Detects negative cycles correctly
- Works with negative edge weights (discounts)
- Provides readable output with node names

---

## Question 3: Versioned Document Sync

### Problem Description
Transform version A to version B with minimum edit cost, using operations:
- Insert a line
- Delete a line
- Replace a line

### Classic DP Problem Mapping
This problem maps to the **Edit Distance (Levenshtein Distance)** problem.

### Dynamic Programming Analysis

#### State Definition
`dp[i][j]` = minimum cost to transform `A[0..i-1]` (first i lines of A) to `B[0..j-1]` (first j lines of B)

#### Base Cases
```
dp[0][j] = j × insert_cost        (insert all j lines from B)
dp[i][0] = i × delete_cost        (delete all i lines from A)
dp[0][0] = 0                      (empty to empty, no cost)
```

#### State Transition Formula
```
If A[i-1] == B[j-1]:
    dp[i][j] = dp[i-1][j-1]       (lines match, no cost)
Else:
    dp[i][j] = min(
        dp[i-1][j] + delete_cost,      # Delete line from A
        dp[i][j-1] + insert_cost,      # Insert line from B
        dp[i-1][j-1] + replace_cost    # Replace line in A with line from B
    )
```

#### Algorithm Strategy
1. Initialize DP table with base cases
2. Fill table bottom-up:
   - If lines match, take diagonal value (no cost)
   - Otherwise, take minimum of three operations
3. Reconstruct operations by backtracking from dp[m][n]
4. Return minimum cost and operation sequence

#### Complexity Analysis
- **Time Complexity:** O(m × n) where m = length of version A, n = length of version B
- **Space Complexity:** O(m × n) for DP table, or O(min(m, n)) with space optimization

#### Implementation Notes
- Supports custom costs for insert, delete, and replace operations
- Reconstructs and displays the sequence of operations
- Handles edge cases: identical versions, completely different versions, empty versions
- Clear output showing which lines are matched, inserted, deleted, or replaced

---

## Testing and Verification

### Test Cases Included

Each solution includes multiple test cases covering:
1. **Basic functionality** - Standard use cases
2. **Edge cases** - Empty inputs, single items, disconnected graphs, etc.
3. **Boundary conditions** - Maximum constraints, negative values
4. **Real-world scenarios** - Practical examples

### Verification Strategy
- Manual verification of small test cases
- Check that solutions satisfy constraints (capacity, budget)
- Verify optimality by comparing with expected results
- Test edge cases to ensure robustness

---

## Conclusion

All three problems have been successfully modeled as classic dynamic programming problems:
1. **Unbounded Knapsack** for warehouse optimization
2. **Floyd-Warshall** for all-pairs shortest paths
3. **Edit Distance** for document synchronization

Each implementation includes:
- Clear DP state definitions
- Correct base cases and transitions
- Efficient algorithms with proper complexity
- Comprehensive test cases
- Readable code with comments

The solutions demonstrate understanding of dynamic programming principles and their application to real-world optimization problems.

---

## References

- Introduction to Algorithms (CLRS) - Dynamic Programming Chapter
- Classic DP problems: Knapsack, Shortest Paths, Edit Distance
- Algorithm design patterns and optimization techniques

