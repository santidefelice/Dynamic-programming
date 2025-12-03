"""
Homework 5 - Question 3: Versioned Document Sync

Problem Modeling:
This problem maps to the Edit Distance (Levenshtein Distance) problem.
- State: dp[i][j] = minimum cost to transform A[0..i-1] to B[0..j-1]
- Base case: 
    dp[0][j] = cost of inserting j lines
    dp[i][0] = cost of deleting i lines
- State transition:
    dp[i][j] = min(
        dp[i-1][j] + delete_cost,      # Delete line from A
        dp[i][j-1] + insert_cost,       # Insert line into A
        dp[i-1][j-1] + (0 if A[i-1]==B[j-1] else replace_cost)  # Replace or match
    )

Complexity Analysis:
- Time: O(m * n) where m = length of version A, n = length of version B
- Space: O(m * n) or O(min(m, n)) with space optimization
"""

def document_sync(version_a, version_b, insert_cost=1, delete_cost=1, replace_cost=1):
    """
    Compute minimum cost to sync version A to version B.
    
    Args:
        version_a: List of lines in old version
        version_b: List of lines in new version
        insert_cost: Cost to insert a line
        delete_cost: Cost to delete a line
        replace_cost: Cost to replace a line
    
    Returns:
        Minimum edit cost and the edit operations sequence
    """
    m, n = len(version_a), len(version_b)
    
    # dp[i][j] = minimum cost to transform A[0..i-1] to B[0..j-1]
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Base cases
    for i in range(1, m + 1):
        dp[i][0] = i * delete_cost  # Delete all lines from A
    for j in range(1, n + 1):
        dp[0][j] = j * insert_cost  # Insert all lines from B
    
    # Fill DP table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if version_a[i-1] == version_b[j-1]:
                # Lines match, no cost
                dp[i][j] = dp[i-1][j-1]
            else:
                # Choose minimum of delete, insert, or replace
                dp[i][j] = min(
                    dp[i-1][j] + delete_cost,      # Delete line from A
                    dp[i][j-1] + insert_cost,      # Insert line from B
                    dp[i-1][j-1] + replace_cost    # Replace line
                )
    
    # Reconstruct operations
    operations = []
    i, j = m, n
    while i > 0 or j > 0:
        if i > 0 and j > 0 and version_a[i-1] == version_b[j-1]:
            operations.append(("MATCH", version_a[i-1], None))
            i -= 1
            j -= 1
        elif i > 0 and j > 0 and dp[i][j] == dp[i-1][j-1] + replace_cost:
            operations.append(("REPLACE", version_a[i-1], version_b[j-1]))
            i -= 1
            j -= 1
        elif i > 0 and dp[i][j] == dp[i-1][j] + delete_cost:
            operations.append(("DELETE", version_a[i-1], None))
            i -= 1
        else:  # j > 0 and dp[i][j] == dp[i][j-1] + insert_cost
            operations.append(("INSERT", None, version_b[j-1]))
            j -= 1
    
    operations.reverse()
    return dp[m][n], operations


def print_sync_operations(operations, version_a, version_b):
    """Print the sync operations in a readable format."""
    print("\nSync Operations:")
    print("-" * 70)
    op_num = 1
    a_idx = 0
    b_idx = 0
    
    for op, line_a, line_b in operations:
        if op == "MATCH":
            print(f"{op_num}. MATCH: '{line_a}' (no change)")
            a_idx += 1
            b_idx += 1
        elif op == "DELETE":
            print(f"{op_num}. DELETE: '{line_a}' (line {a_idx+1} from version A)")
            a_idx += 1
        elif op == "INSERT":
            print(f"{op_num}. INSERT: '{line_b}' (line {b_idx+1} from version B)")
            b_idx += 1
        elif op == "REPLACE":
            print(f"{op_num}. REPLACE: '{line_a}' -> '{line_b}'")
            a_idx += 1
            b_idx += 1
        op_num += 1


def main():
    print("=" * 70)
    print("Question 3: Versioned Document Sync (Edit Distance)")
    print("=" * 70)
    
    # Test Case 1: Basic case - simple edits
    print("\n--- Test Case 1: Basic case ---")
    version_a1 = [
        "def hello():",
        "    print('Hello')",
        "    return True"
    ]
    version_b1 = [
        "def hello():",
        "    print('Hello World')",
        "    return True"
    ]
    
    print("Version A:")
    for i, line in enumerate(version_a1, 1):
        print(f"  {i}. {line}")
    print("\nVersion B:")
    for i, line in enumerate(version_b1, 1):
        print(f"  {i}. {line}")
    
    cost1, ops1 = document_sync(version_a1, version_b1)
    print(f"\nMinimum sync cost: {cost1}")
    print_sync_operations(ops1, version_a1, version_b1)
    
    # Test Case 2: More complex edits
    print("\n--- Test Case 2: Complex edits (insertions and deletions) ---")
    version_a2 = [
        "import sys",
        "def main():",
        "    x = 10",
        "    print(x)"
    ]
    version_b2 = [
        "import sys",
        "import os",
        "def main():",
        "    x = 10",
        "    y = 20",
        "    print(x + y)"
    ]
    
    print("Version A:")
    for i, line in enumerate(version_a2, 1):
        print(f"  {i}. {line}")
    print("\nVersion B:")
    for i, line in enumerate(version_b2, 1):
        print(f"  {i}. {line}")
    
    cost2, ops2 = document_sync(version_a2, version_b2)
    print(f"\nMinimum sync cost: {cost2}")
    print_sync_operations(ops2, version_a2, version_b2)
    
    # Test Case 3: Edge case - identical versions
    print("\n--- Test Case 3: Edge case - identical versions ---")
    version_a3 = ["line1", "line2", "line3"]
    version_b3 = ["line1", "line2", "line3"]
    
    print("Version A:", version_a3)
    print("Version B:", version_b3)
    cost3, ops3 = document_sync(version_a3, version_b3)
    print(f"\nMinimum sync cost: {cost3}")
    print_sync_operations(ops3, version_a3, version_b3)
    
    # Test Case 4: Edge case - completely different
    print("\n--- Test Case 4: Edge case - completely different versions ---")
    version_a4 = ["old1", "old2"]
    version_b4 = ["new1", "new2", "new3"]
    
    print("Version A:", version_a4)
    print("Version B:", version_b4)
    cost4, ops4 = document_sync(version_a4, version_b4)
    print(f"\nMinimum sync cost: {cost4}")
    print_sync_operations(ops4, version_a4, version_b4)
    
    # Test Case 5: Edge case - empty version A
    print("\n--- Test Case 5: Edge case - empty version A ---")
    version_a5 = []
    version_b5 = ["new1", "new2"]
    
    print("Version A:", version_a5)
    print("Version B:", version_b5)
    cost5, ops5 = document_sync(version_a5, version_b5)
    print(f"\nMinimum sync cost: {cost5}")
    print_sync_operations(ops5, version_a5, version_b5)
    
    # Test Case 6: Edge case - empty version B
    print("\n--- Test Case 6: Edge case - empty version B ---")
    version_a6 = ["old1", "old2"]
    version_b6 = []
    
    print("Version A:", version_a6)
    print("Version B:", version_b6)
    cost6, ops6 = document_sync(version_a6, version_b6)
    print(f"\nMinimum sync cost: {cost6}")
    print_sync_operations(ops6, version_a6, version_b6)
    
    # Test Case 7: Custom costs
    print("\n--- Test Case 7: Custom operation costs ---")
    version_a7 = ["line1", "line2", "line3"]
    version_b7 = ["line1", "line4", "line3"]
    
    print("Version A:", version_a7)
    print("Version B:", version_b7)
    print("Costs: insert=2, delete=2, replace=3")
    cost7, ops7 = document_sync(version_a7, version_b7, insert_cost=2, delete_cost=2, replace_cost=3)
    print(f"\nMinimum sync cost: {cost7}")
    print_sync_operations(ops7, version_a7, version_b7)
    
    # Test Case 8: Real-world example - code refactoring
    print("\n--- Test Case 8: Real-world example - code refactoring ---")
    version_a8 = [
        "# Old implementation",
        "def calculate(x):",
        "    result = x * 2",
        "    return result"
    ]
    version_b8 = [
        "# New implementation",
        "def calculate(x):",
        "    # Multiply by 2",
        "    result = x * 2",
        "    # Return result",
        "    return result"
    ]
    
    print("Version A:")
    for i, line in enumerate(version_a8, 1):
        print(f"  {i}. {line}")
    print("\nVersion B:")
    for i, line in enumerate(version_b8, 1):
        print(f"  {i}. {line}")
    
    cost8, ops8 = document_sync(version_a8, version_b8)
    print(f"\nMinimum sync cost: {cost8}")
    print_sync_operations(ops8, version_a8, version_b8)


if __name__ == "__main__":
    main()

