import sys; input = sys.stdin.readline
from collections import *
R, C, K, S = map(int, input().split())
M = [[*map(int, input().split())] for _ in range(R)]
L = {int(input()):R*C+i for i in range(S)}
G = [[] for _ in range(R*C+S)]
H = [[] for _ in range(R*C+S)]
T = ((0, 1), (0, -1), (1, 0), (-1, 0))
for r in range(R):
    for c in range(C):
        u = M[r][c]
        if u<1: continue
        x = L[u] if u in L else r*C+c
        for dr, dc in T:
            if R>r+dr>-1<c+dc<C:
                v = M[r+dr][c+dc]
                if v<1: continue
                w = L[v] if v in L else (r+dr)*C+c+dc
                A = G if u-v else H
                A[w] += [x]; A[x] += [w]
D = [10**9]*(R*C+S); s = M[0][0]; Q = deque([s:=L[s] if s in L else 0]); D[s] = 0
while Q:
    u = Q.popleft()
    for v in G[u]:
        if D[v]>D[u]+1: D[v] = D[u]+1; Q.append(v)
    for v in H[u]:
        if D[v]>D[u]: D[v] = D[u]; Q.appendleft(v)
s = M[-1][-1]; s = L[s] if s in L else R*C-1; print(D[s] if D[s]<1e9 else -1)