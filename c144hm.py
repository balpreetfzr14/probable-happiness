def total_formula(n):
    """The odd numbers 1 + 3 + 5 + ... add up to n * n."""
    return n * n, 1


def total_loop(n):
    total, steps = 0, 0
    for lap in range(1, n + 1):
        total = total + (2 * lap - 1)
        steps = steps + 1
    return total, steps


def total_point_by_point(n):
    total, steps = 0, 0
    for lap in range(1, n + 1):
        for point in range(2 * lap - 1):
            total = total + 1
            steps = steps + 1
    return total, steps


for n in [5, 50]:
    print("Laps:", n)
    print("  Formula        total =", total_formula(n)[0], "  steps =", total_formula(n)[1])
    print("  Loop           total =", total_loop(n)[0], "  steps =", total_loop(n)[1])
    print("  Point by point total =", total_point_by_point(n)[0], "  steps =", total_point_by_point(n)[1])
print()
print("Formula: O(1) time. Loop: O(n) time. Point by point: O(n^2) time.")
print("All three keep only a few numbers: O(1) extra space.")