#!/usr/bin/python3
"""Print every arrangement of N mutually non-attacking queens."""
import sys


def solve(n, row, solution, columns, descending, ascending):
    """Place one queen in each row using diagonal and column constraints."""
    if row == n:
        print([[r, c] for r, c in enumerate(solution)])
        return
    for column in range(n):
        if (column in columns or row - column in descending or
                row + column in ascending):
            continue
        solution.append(column)
        columns.add(column)
        descending.add(row - column)
        ascending.add(row + column)
        solve(n, row + 1, solution, columns, descending, ascending)
        solution.pop()
        columns.remove(column)
        descending.remove(row - column)
        ascending.remove(row + column)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: nqueens N")
        sys.exit(1)
    try:
        n = int(sys.argv[1])
    except ValueError:
        print("N must be a number")
        sys.exit(1)
    if n < 4:
        print("N must be at least 4")
        sys.exit(1)
    solve(n, 0, [], set(), set(), set())
