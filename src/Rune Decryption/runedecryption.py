class UFDS:
    def __init__(s, N): s.p = [*range(N)]; s.r = [0]*N; s.n = 0
    def find(s, i):
        if s.p[i] == i: return i
        v = [i]
        while s.p[i] != i: i = s.p[i]; v += [i]
        for u in v: s.p[u] = i
        return i
    def union(s, i, j):
        if (x:=s.find(i)) == (y:=s.find(j)): return
        s.n -= 1
        if s.r[x] > s.r[y]: s.p[y] = x
        else: s.p[x] = y; s.r[y] += s.r[x] == s.r[y]

N, *A = map(int, open(S:=0).read().split())
U = UFDS(N*N)
P = {i:[] for i in A}
for i in range(N*N): P[A[i]] += [(i//N, i%N)]
for t in sorted(P)[::-1]:
    for r, c in P[t]: S += 1; U.n += 1
    for r, c in P[t]:
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            if N>r+dr>-1<c+dc<N and A[v:=(r+dr)*N+c+dc] >= t: U.union(r*N+c, v)
    if U.n == 1 and S >= N: print(t); exit()