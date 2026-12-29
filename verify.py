#!/usr/bin/env python3
"""Independent verification (stdlib only): witnesses, controls, anchors."""
import json, itertools, random, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
res = json.loads((HERE / "results.json").read_text())

def fork_free(A):
    S = set(A)
    for a in A:
        cnt = sum(1 for b in A if b != a and b % a == 0)
        if cnt >= 2:
            return False, a
    return True, None

def ilp_ok(n, A):
    S = set(A)
    for a in range(1, n // 3 + 1):
        mult = list(range(2 * a, n + 1, a)); k = len(mult)
        if k >= 2 and sum(b in S for b in mult) + (k - 1) * (a in S) > k:
            return False
    return True

ok = True
for ns, entry in sorted(res.items(), key=lambda kv: int(kv[0])):
    n, f, A = int(ns), entry["f"], entry["witness"]
    good, bad = fork_free(A)
    checks = [len(A) == f, len(set(A)) == len(A), all(1 <= a <= n for a in A),
              good, ilp_ok(n, A), f >= -(-2 * n // 3)]
    print(n, "f=", f, "checks=", checks)
    ok &= all(checks)

# Negative / planted controls: checker must reject these.
assert fork_free([2, 4, 6])[0] is False          # 2 divides 4 and 6
assert fork_free([1, 2, 3])[0] is False          # 1 divides 2 and 3
assert fork_free([6, 8, 9])[0] is True
assert ilp_ok(6, [2, 4, 6]) is False
print("planted controls PASS")

# Constraint equivalence on all subsets of [12] and random subsets of [60].
for r in range(13):
    for A in itertools.combinations(range(1, 13), r):
        assert fork_free(list(A))[0] == ilp_ok(12, list(A)), A
rng = random.Random(1062)
for _ in range(20000):
    A = [a for a in range(1, 61) if rng.random() < 0.67]
    assert fork_free(A)[0] == ilp_ok(60, A)
print("constraint-equivalence PASS (all subsets of [12], 20000 random of [60])")

# Anchors: brute-force f(n), n<=22, vs OEIS A038372 initial terms.
oeis = [1,2,2,3,4,4,5,6,6,7,8,8,9,10,10,11,12,12,13,14,14,15]
for n in range(1, 23):
    best = 0
    for mask in range(1 << n):
        A = [a + 1 for a in range(n) if mask >> a & 1]
        if len(A) > best and fork_free(A)[0]:
            best = len(A)
    assert best == oeis[n - 1], (n, best, oeis[n - 1])
print("brute-force anchors f(1..22) == OEIS A038372 PASS")
print("ALL CHECKS PASS" if ok else "FAILURE")
sys.exit(0 if ok else 1)
