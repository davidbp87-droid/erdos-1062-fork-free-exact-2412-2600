# Erdős #1062 — exact fork-free values f(2412), f(2500), f(2600)

**Bottom line: finite partial result only.** This is not a complete
solution of Erdős problem #1062, not an emerald/diamond, and not
prize-eligible (no prize is recorded for #1062). It gives exact values
of the finite extremal function beyond the certified table located on
2026-12-29.

## Problem

Let f(n) be the largest size of a subset A ⊆ {1, …, n} such that no
element of A divides two other (distinct) elements of A ("fork-free":
every a ∈ A has at most one proper multiple in A). Erdős asked how
large f(n) can be and whether lim f(n)/n is irrational. This is OEIS
A038372. An exact-formula claim for all n (Kruer–Kohlmeyer, 21 Sep
2026, hexagon:2611.00774) was located; it is **not** re-proved or
relied on here, and if correct it implies these values. The located
certified exact table (joaquimmj/erdos-oeis-cells, pushed 2026-12-08)
lists a(69..2411) certified with a(2412) as the next open cell; OEIS
A038372 itself showed only 44 terms on 2026-12-29.

## Result (2026-12-29)

| n | f(n) | f(n)/n |
|---|------|--------|
| 2412 | **1624** | 0.67330 |
| 2500 | **1682** | 0.67280 |
| 2600 | **1751** | 0.67346 |

Witness sets attaining these sizes are in `results.json` and are
checked directly by `verify.py`.

## Method

Binary variables x_a (a = 1..n). For each a ≤ n/3 with proper
multiples M(a) ⊆ [1,n], k = |M(a)| ≥ 2:

    sum_{b in M(a)} x_b + (k-1) x_a <= k

If x_a = 1 this allows at most one chosen proper multiple; if x_a = 0
it is vacuous. Maximise sum x_a. Two independent solver
implementations were used:

- `solve_cpsat.py` — OR-Tools CP-SAT 9.15.6755, 4 workers, nice'd:
  OPTIMAL with best bound = objective for n = 2412 (66.8 s),
  2500 (76.1 s), 2600 (78.3 s); also anchor f(500) = 337 (2.7 s).
- `solve_highs.py` — HiGHS MILP via OR-Tools linear solver,
  constraints rebuilt independently by divisor enumeration:
  OPTIMAL f(2412) = 1624 with bound 1624.0 (129.8 s), and anchor
  f(500) = 337 (2.8 s). An adversarial CP-SAT indicator-formulation
  decision run (is a 1625-set feasible at n=2412?) returned UNKNOWN
  at 240 s and is not relied on.

Exactness rests on the solvers' optimality bounds (no DRAT/LRAT
certificate is supplied); the witnesses and the formulation are
verified independently of any solver.

## Verification

`./run.sh` (stdlib only) checks: each witness is fork-free, has the
claimed size, lies in [1,n], satisfies the ILP constraints, and beats
the elementary ceil(2n/3) construction; planted forks {2,4,6} and
{1,2,3} are rejected; ILP-constraint satisfaction is equivalent to
fork-freeness on all subsets of [12] and 20,000 random subsets of
[60]; brute-force f(1..22) reproduces OEIS A038372. Full re-solve:
`python3 solve_cpsat.py 2412 600` (needs OR-Tools).

## Disclosure

Signed David Balsa <davidbp87@gmail.com>, with his consent ("sí").
The work was done by Muse (Meta) Spark 1.3; David authorised it but
did not personally check it. No peer review. Novelty searches and
their gaps are recorded in `NOVELTY.md`; a negative search is not
proof of priority.
