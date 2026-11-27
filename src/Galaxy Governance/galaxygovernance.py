N, M, K = map(int, input().split())
G = [[] for _ in range(N)]
D = [0]*N
for _ in range(M):
    a, b = map(int, input().split())
    a -= 1; b -= 1
    G[a] += [b]; G[b] += [a]
    D[a] += 1; D[b] += 1
Q = [i for i in range(N) if D[i]<=K]
for u in Q:
    for v in G[u]:
        D[v] -= 1
        if D[v]==K: Q.append(v)
C = [0]*N
for u in Q[::-1]:
    s = {C[v] for v in G[u]}; c = 1
    while c in s: c += 1
    C[u] = c
print(*C)