# Homework 5 - Dynamic Programming Solutions

## Submission Contents

This submission contains solutions to three dynamic programming problems:

1. **Q1_warehouse_inventory.py** - Warehouse Inventory Optimization (Unbounded Knapsack)
2. **Q2_freight_routing.py** - Global Freight Routing (Floyd-Warshall Algorithm)
3. **Q3_document_sync.py** - Versioned Document Sync (Edit Distance)
4. **Report.md** - Comprehensive analysis report

## How to Run

Each Python file can be run independently:

```bash
python Q1_warehouse_inventory.py
python Q2_freight_routing.py
python Q3_document_sync.py
```

All files include comprehensive test cases with clear output messages.

## Requirements

- Python 3.x (no external dependencies required)
- Standard library only

## Problem Summaries

### Question 1: Warehouse Inventory Optimization
Maximizes profit (revenue - cost) given warehouse capacity and optional budget constraints. Items can be purchased multiple times (unbounded knapsack variant).

### Question 2: Global Freight Routing
Computes shortest shipping costs between all pairs of distribution centers and detects negative cycles using Floyd-Warshall algorithm.

### Question 3: Versioned Document Sync
Finds minimum cost to transform one document version to another using insert, delete, and replace operations (Edit Distance problem).

## Report

See `Report.md` for detailed analysis including:
- Problem modeling to classic DP problems
- State definitions, base cases, and transition formulas
- Complexity analysis
- Implementation notes

# Dynamic-programming
