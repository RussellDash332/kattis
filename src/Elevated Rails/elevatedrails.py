import sys; input = sys.stdin.readline
N, K = map(int, input().split())
G = [[] for _ in range(N)]; C = [0]*N; D = [N]*N; E = [N]*N; F = [N]*N; T = [0]*N; M = [0]*3; t = -1
for _ in range(N-3): a, b = map(int, input().split()); a -= 1; b -= 1; G[a] += [b]; G[b] += [a]
for i in range(N):
    if D[i] < N: continue
    Q = [i]; D[i] = 0; t += 1
    for u in Q:
        for v in G[u]:
            if D[v]>D[u]+1: D[v] = D[u]+1; Q += [v]
    E[s:=max(Q, key=lambda x:D[x])] = 0; Q = [s]
    for u in Q:
        for v in G[u]:
            if E[v]>E[u]+1: E[v] = E[u]+1; Q += [v]
    F[s:=max(Q, key=lambda x:E[x])] = 0; Q = [s]
    for u in Q:
        for v in G[u]:
            if F[v]>F[u]+1: F[v] = F[u]+1; Q += [v]
    for u in Q: C[u] = max(E[u], F[u]); T[u] = t; M[t] = max(M[t], C[u])
for _ in range(K): a, b = map(int, input().split()); a -= 1; b -= 1; print(C[a]+C[b]+M[3-T[a]-T[b]]+3)