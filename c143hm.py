# DSCM4L2 After Class Project: My Quiz Result Searcher (complete solution)
# How to run: python3 quiz_searcher.py, or paste into one Google Colab cell and press Run.
# A teacher searches a class's quiz scores and looks for pairs of students with the
# same score. Count the checks for 8 and 16 students and classify each by its growth.


def count_checks(scores, target):
    """Linear search: return (index or -1, checks made)."""
    checks = 0
    for i in range(len(scores)):
        checks = checks + 1
        if scores[i] == target:
            return i, checks
    return -1, checks


def same_score_pairs(scores):
    """Compare every pair of students once: return (pairs with the same score, checks)."""
    pairs = 0
    checks = 0
    for i in range(len(scores)):
        for j in range(i + 1, len(scores)):
            checks = checks + 1
            if scores[i] == scores[j]:
                pairs = pairs + 1
    return pairs, checks


def same_score_pairs_fast(scores):
    """Optimal: count how often each score was seen before (dictionary): n checks."""
    seen = {}
    pairs = 0
    for s in scores:
        pairs = pairs + seen.get(s, 0)
        seen[s] = seen.get(s, 0) + 1
    return pairs, len(scores)


class_a = [45, 62, 78, 85, 91, 56, 73, 62]
class_b = class_a + [88, 45, 70, 99, 62, 81, 77, 50]
results = []
for scores in [class_a, class_b]:
    n = len(scores)
    best = count_checks(scores, scores[0])[1]
    missing = count_checks(scores, 100)[1]
    pairs, pair_checks = same_score_pairs(scores)
    fast_pairs, fast_checks = same_score_pairs_fast(scores)
    results.append((missing, pair_checks))
    print(f"{n} students: best search {best} check, missing score {missing} checks")
    print(f"  same-score pairs: {pairs} with {pair_checks} checks (every pair);"
          f" {fast_pairs} with {fast_checks} checks (dictionary)")
print()
print("From 8 to 16 students (x2):")
print("  missing-score search: x", results[1][0] / results[0][0], "-> O(n), best case Omega(1)")
print("  same-score pairs    : x", round(results[1][1] / results[0][1], 2), "-> O(n^2), always n(n - 1)/2 checks")
print("  dictionary version  : n checks -> O(n) time on average, O(n) extra space (the best way)")