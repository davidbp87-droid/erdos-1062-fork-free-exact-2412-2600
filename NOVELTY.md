# Novelty check — Erdős #1062 exact values (2026-12-29)

Claim: f(2412) = 1624, f(2500) = 1682, f(2600) = 1751, exact by
CP-SAT optimality, with HiGHS MILP cross-check optimal at n=2412,
extending the located certified table whose next open cell was
a(2412). Finite partial only; not complete, no prize recorded.

Checked 2026-12-29 before publishing:

- OEIS A038372 page: 44 terms shown (offset 1), Links section empty in
  extraction; EPAD review states the b-file lists n ≤ 44. No term
  a(2412) in OEIS as located. (B-file itself not separately fetched:
  gap declared.)
- joaquimmj/erdos-oeis-cells (GitHub, pushed 2026-12-08, head
  f0ef88a): a(45..68) by MaliciousMusic, a(69..2411) certified there,
  next open cell a(2412). This is the frontier extended here.
- EPAD (erdosproblemaday.com): report #1062 exact table to n=200;
  submission mw5hp5 (PARTIAL, reviewed 2026-12-01) exact 201..500 and
  selected n to 1500 (f(1500)=1009); submission uilnwa (VERIFIED
  2026-12-27) concerns the dual in-fork problem, not f(n) values.
  No EPAD value at n ≥ 2412 located.
- teorth/erdosproblems and erdosproblems.com status as mirrored:
  #1062 OPEN (Lean), no prize; AI-contributions wiki lists Davis
  partial (Apr 2026). Exact-formula + irrationality claim:
  Kruer–Kohlmeyer, hexagon:2611.00774 (21 Sep 2026), and a Lean
  proof accepted on conjectures.io (Sep 2026) for irrationality.
  These claims, if correct, imply f(2412) etc.; they are not relied
  on, and priority for the values as consequences of a formula is
  explicitly not claimed — only independent exact computation beyond
  the located certified table.
- Zenodo/DataCite: web searches for "Erdos 1062 A038372 2412" etc.
  located no record with these values (negative search ≠ priority;
  no exhaustive DataCite API audit: gap declared).
- Own repos (davidbp87-droid, 528 listed 2026-12-29): no erdos-1062-*
  repo; no duplication of published own work, special list, #592,
  batch bb, or bc1 #292.

Adversarial notes: formulation equivalence brute-checked (verify.py);
solver optimality is trusted for the upper bound (no DRAT/LRAT
certificate); a wrong-but-plausible value would most likely come from
a formulation error, which the equivalence check and the anchors
f(29)=21 (OEIS example), f(44)=30, f(500)=337 (EPAD) guard against.
