import sys,time
from ortools.linear_solver import pywraplp
# Independent second implementation: HiGHS MILP, constraints built by
# enumerating, for each b, its proper divisors a with at least two proper
# multiples <= n.  For such a: sum_{proper multiples b of a} x_b + (k_a-1)x_a <= k_a.
def solve(n,tlim=600):
    solver=pywraplp.Solver.CreateSolver('HIGHS')
    solver.SetTimeLimit(int(tlim*1000))
    x=[None]+[solver.IntVar(0,1,f'x{a}') for a in range(1,n+1)]
    mult={a:[] for a in range(1,n//3+1)}
    for b in range(2,n+1):
        d=1
        while d*d<=b:
            if b%d==0:
                for a in (d,b//d):
                    if a<b and a<=n//3: mult[a].append(b)
            d+=1
    for a,bs in mult.items():
        bs=sorted(set(bs)); k=len(bs)
        if k>=2:
            solver.Add(sum(x[b] for b in bs)+(k-1)*x[a]<=k)
    solver.Maximize(sum(x[1:]))
    t=time.time(); st=solver.Solve(); dt=time.time()-t
    print('n',n,'status',st,'time',round(dt,3),flush=True)
    if st in (pywraplp.Solver.OPTIMAL,pywraplp.Solver.FEASIBLE):
        A=[a for a in range(1,n+1) if x[a].solution_value()>0.5]
        print('objective',len(A),'bound',solver.Objective().BestBound())
        print('A=',','.join(map(str,A)))
        bad=[a for a in A if sum(1 for b in A if b!=a and b%a==0)>=2]
        print('bad',bad)
    return st
if __name__=='__main__':
    solve(int(sys.argv[1]), float(sys.argv[2]) if len(sys.argv)>2 else 600)
