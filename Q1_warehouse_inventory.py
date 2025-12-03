"""
Homework 5 - Question 1: Warehouse Inventory Optimization

Problem Modeling:
This problem maps to the Unbounded Knapsack Problem variant.
- State: dp[i][w][c] = maximum profit using first i items, weight w, cost c
- Base case: dp[0][0][0] = 0, all others = -infinity
- State transition: For each item, we can take it multiple times (unbounded)

Complexity Analysis:
- Time: O(n * W * C) where n = number of items, W = capacity, C = budget
- Space: O(W * C) with space optimization
"""

def warehouse_inventory_optimization(items, capacity, budget=None):
    """
    Maximize profit = sum(revenues) - sum(costs) given capacity and optional budget.
    
    Args:
        items: List of tuples (cost, revenue, weight)
        capacity: Maximum weight capacity W
        budget: Optional budget limit C
    
    Returns:
        Maximum profit and selected items configuration
    """
    n = len(items)
    
    # If no budget constraint, only consider weight
    if budget is None:
        # dp[w] = maximum profit achievable with weight w
        dp = [-float('inf')] * (capacity + 1)
        dp[0] = 0
        
        # Track which items were selected
        item_count = [0] * n
        
        for w in range(capacity + 1):
            for i, (cost, revenue, weight) in enumerate(items):
                if w >= weight:
                    profit = revenue - cost
                    if dp[w - weight] + profit > dp[w]:
                        dp[w] = dp[w - weight] + profit
        
        # Find maximum profit
        max_profit = max(dp)
        
        # Reconstruct solution
        w = capacity
        while w >= 0 and dp[w] != max_profit:
            w -= 1
        
        return max_profit, dp
        
    else:
        # With budget constraint: dp[w][c] = maximum profit with weight w and cost c
        dp = [[-float('inf')] * (budget + 1) for _ in range(capacity + 1)]
        dp[0][0] = 0
        
        for w in range(capacity + 1):
            for c in range(budget + 1):
                for i, (cost, revenue, weight) in enumerate(items):
                    if w >= weight and c >= cost:
                        profit = revenue - cost
                        if dp[w - weight][c - cost] + profit > dp[w][c]:
                            dp[w][c] = dp[w - weight][c - cost] + profit
        
        # Find maximum profit
        max_profit = -float('inf')
        for w in range(capacity + 1):
            for c in range(budget + 1):
                max_profit = max(max_profit, dp[w][c])
        
        return max_profit, dp


def warehouse_inventory_with_reconstruction(items, capacity, budget=None):
    """
    Enhanced version that reconstructs the solution.
    """
    n = len(items)
    
    if budget is None:
        dp = [-float('inf')] * (capacity + 1)
        dp[0] = 0
        parent = [None] * (capacity + 1)
        
        for w in range(capacity + 1):
            for i, (cost, revenue, weight) in enumerate(items):
                if w >= weight:
                    profit = revenue - cost
                    if dp[w - weight] + profit > dp[w]:
                        dp[w] = dp[w - weight] + profit
                        parent[w] = (w - weight, i)
        
        max_profit = max(dp)
        max_weight = max(range(capacity + 1), key=lambda w: dp[w])
        
        # Reconstruct
        item_counts = [0] * n
        w = max_weight
        while w > 0 and parent[w] is not None:
            prev_w, item_idx = parent[w]
            item_counts[item_idx] += 1
            w = prev_w
        
        return max_profit, item_counts
    
    else:
        dp = [[-float('inf')] * (budget + 1) for _ in range(capacity + 1)]
        dp[0][0] = 0
        parent = [[None] * (budget + 1) for _ in range(capacity + 1)]
        
        for w in range(capacity + 1):
            for c in range(budget + 1):
                for i, (cost, revenue, weight) in enumerate(items):
                    if w >= weight and c >= cost:
                        profit = revenue - cost
                        if dp[w - weight][c - cost] + profit > dp[w][c]:
                            dp[w][c] = dp[w - weight][c - cost] + profit
                            parent[w][c] = (w - weight, c - cost, i)
        
        max_profit = -float('inf')
        max_w, max_c = 0, 0
        for w in range(capacity + 1):
            for c in range(budget + 1):
                if dp[w][c] > max_profit:
                    max_profit = dp[w][c]
                    max_w, max_c = w, c
        
        # Reconstruct
        item_counts = [0] * n
        w, c = max_w, max_c
        while w > 0 or c > 0:
            if parent[w][c] is None:
                break
            prev_w, prev_c, item_idx = parent[w][c]
            item_counts[item_idx] += 1
            w, c = prev_w, prev_c
        
        return max_profit, item_counts


def main():
    print("=" * 70)
    print("Question 1: Warehouse Inventory Optimization")
    print("=" * 70)
    
    # Test Case 1: Basic case without budget constraint
    print("\n--- Test Case 1: Basic case (no budget constraint) ---")
    items1 = [
        (10, 25, 5),   # Item 0: cost=10, revenue=25, weight=5 (profit=15)
        (15, 30, 8),   # Item 1: cost=15, revenue=30, weight=8 (profit=15)
        (20, 45, 10),  # Item 2: cost=20, revenue=45, weight=10 (profit=25)
    ]
    capacity1 = 20
    profit1, counts1 = warehouse_inventory_with_reconstruction(items1, capacity1)
    print(f"Items: {items1}")
    print(f"Capacity: {capacity1}")
    print(f"Maximum Profit: {profit1}")
    print(f"Item counts: {counts1}")
    total_weight1 = sum(counts1[i] * items1[i][2] for i in range(len(items1)))
    print(f"Total weight used: {total_weight1}/{capacity1}")
    
    # Test Case 2: With budget constraint
    print("\n--- Test Case 2: With budget constraint ---")
    items2 = [
        (5, 20, 3),    # Item 0: cost=5, revenue=20, weight=3 (profit=15)
        (10, 30, 5),   # Item 1: cost=10, revenue=30, weight=5 (profit=20)
        (8, 25, 4),    # Item 2: cost=8, revenue=25, weight=4 (profit=17)
    ]
    capacity2 = 15
    budget2 = 30
    profit2, counts2 = warehouse_inventory_with_reconstruction(items2, capacity2, budget2)
    print(f"Items: {items2}")
    print(f"Capacity: {capacity2}, Budget: {budget2}")
    print(f"Maximum Profit: {profit2}")
    print(f"Item counts: {counts2}")
    total_weight = sum(counts2[i] * items2[i][2] for i in range(len(items2)))
    total_cost = sum(counts2[i] * items2[i][0] for i in range(len(items2)))
    print(f"Total weight used: {total_weight}/{capacity2}")
    print(f"Total cost: {total_cost}/{budget2}")
    
    # Test Case 3: Edge case - no feasible solution
    print("\n--- Test Case 3: Edge case - items too heavy ---")
    items3 = [
        (10, 20, 50),  # Item too heavy for capacity
    ]
    capacity3 = 20
    profit3, counts3 = warehouse_inventory_with_reconstruction(items3, capacity3)
    print(f"Items: {items3}")
    print(f"Capacity: {capacity3}")
    print(f"Maximum Profit: {profit3}")
    print(f"Item counts: {counts3}")
    
    # Test Case 4: Edge case - negative profit items
    print("\n--- Test Case 4: Edge case - some items have negative profit ---")
    items4 = [
        (10, 8, 5),    # Item 0: negative profit (-2)
        (5, 12, 3),    # Item 1: positive profit (7)
        (8, 15, 4),    # Item 2: positive profit (7)
    ]
    capacity4 = 20
    profit4, counts4 = warehouse_inventory_with_reconstruction(items4, capacity4)
    print(f"Items: {items4}")
    print(f"Capacity: {capacity4}")
    print(f"Maximum Profit: {profit4}")
    print(f"Item counts: {counts4}")
    
    # Test Case 5: Single item type
    print("\n--- Test Case 5: Single item type ---")
    items5 = [
        (5, 15, 3),    # Single item type
    ]
    capacity5 = 10
    profit5, counts5 = warehouse_inventory_with_reconstruction(items5, capacity5)
    print(f"Items: {items5}")
    print(f"Capacity: {capacity5}")
    print(f"Maximum Profit: {profit5}")
    print(f"Item counts: {counts5}")
    print(f"Expected: {capacity5 // items5[0][2]} items = {(capacity5 // items5[0][2]) * (items5[0][1] - items5[0][0])} profit")


if __name__ == "__main__":
    main()

