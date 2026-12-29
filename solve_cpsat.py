#!/usr/bin/env python3
"""Exact f(n) for Erdos #1062 by CP-SAT (OR-Tools).

f(n) = largest subset A of {1..n} with no element dividing two others
(fork-free).  Binary x_a.  For a <= n/3 let M(a) be its proper multiples
<= n, k=|M(a)|>=2.  Constraint: sum_{b in M(a)} x_b + (k-1) x_a <= k.
If x_a=1 this says at most one proper multiple is chosen; if x_a=0 it is
vacuous (sum <= k).  Maximise sum x_a.  OPTIMAL status with best bound
equal to the objective certifies exactness (solver-internal proof).
Usage: solve_cpsat.py N [time_limit_seconds]
"""
import sys, time
from ortools.sat.python import cp_model

def solve(n, tlim=600.0):
    m = cp_model.CpModel()
    x = [None] + [m.NewBoolVar(f"x{a}") for a in range(1, n + 1)]
    for a in range(1, n // 3 + 1):
        mult = list(range(2 * a, n + 1, a)); k = len(mult)
        if k >= 2:
            m.Add(sum(x[b] for b in mult) + (k - 1) * x[a] <= k)
    for a in range(1, n + 1):
        m.AddHint(x[a], 1 if a > n // 3 else 0)
    m.Maximize(sum(x[1:]))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tlim
    s.parameters.num_search_workers = 4
    t = time.time(); st = s.Solve(m); dt = time.time() - t
    print(f"n={n} status={s.StatusName(st)} time={dt:.2f}s")
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        A = [a for a in range(1, n + 1) if s.Value(x[a])]
        print(f"objective={len(A)} best_bound={s.BestObjectiveBound()}")
        print("A=" + ",".join(map(str, A)))
        bad = [a for a in A if sum(1 for b in A if b != a and b % a == 0) >= 2]
        print("fork_violations=", bad)
    return st

if __name__ == "__main__":
    solve(int(sys.argv[1]), float(sys.argv[2]) if len(sys.argv) > 2 else 600.0)
