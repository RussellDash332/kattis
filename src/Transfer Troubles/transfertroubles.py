import sys; input = sys.stdin.readline
from collections import *; INF = float('inf')
def BFS(s, t):
    d[s] = 0; q = deque([s])
    while q:
        u = q.popleft()
        if u == t: break
        for idx in AL[u]:
            v, cap, flow = EL[idx]
            if cap > flow and d[v] == -1: d[v] = d[u]+1; q.append(v)
    return d[t] != -1
def DFS(u, t, f=INF):
    if u == t or f == 0: return f
    for i in range(last[u], len(AL[u])):
        last[u] = i; v, cap, flow = EL[AL[u][i]]
        if d[v] != d[u]+1: continue
        pushed = DFS(v, t, min(f, cap-flow))
        if pushed: EL[AL[u][i]][2] += pushed; EL[AL[u][i]^1][2] -= pushed; return pushed
    return 0
def add(u, v, c):
    AL[u].append(len(EL)); EL.append([v, c, 0]); AL[v].append(len(EL)); EL.append([u, 0, 0])
for _ in range(int(input())):
    N, M, P = map(int, input().split()); H = {}
    V = N+2; source, sink = V-2, V-1; EL, AL = [], [[] for _ in range(V)]; mf = ss = 0; d = [-1]*V
    for i in range(N): a, v = input().split(); add(source, i, int(v)); H[a] = i
    for _ in range(M): a, b, v = input().split(); add(H[a], H[b], int(v))
    for _ in range(P): a, v = input().split(); add(H[a], sink, int(v)); ss += int(v)
    while BFS(source, sink):
        last = [0]*V; f = DFS(source, sink)
        while f: mf += f; f = DFS(source, sink)
        d = [-1]*V
    print('yneos'[mf<ss::2])