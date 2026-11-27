for _ in range(int(input())):
    N, M, K = map(int, input().split())
    G = [[] for _ in range(N)]; H = [[] for _ in range(N)]; Z = [-1, None]; I = [0]*N
    for g, e, f in zip((G, H), (M, K), (0, 1)):
        for _ in range(e):
            a, b, w = map(int, input().split())
            if f: a, b = b, a; w = -w
            g[a-1] += [(b-1, -w)]; I[b-1] += 1
    T = [u for u in range(N) if I[u]<1]
    for u in T:
        for v, _ in G[u]+H[u]:
            I[v] -= 1
            if I[v]<1: T += [v]
    for i in range(N):
        s = T[i]; D = [10**9]*N; E = [10**9]*N; D[s] = E[s] = 0; P = [-1]*N; Q = [-1]*N
        for j in range(i, N):
            t = T[j]
            for g, d, p in zip((G, H), (D, E), (P, Q)):
                for u, w in g[t]:
                    if d[u]>d[t]+w: d[u] = d[t]+w; p[u] = t
        for j in range(i+1, N):
            t = T[j]
            if s != t and -D[t]<10**9>E[t] and -D[t]/E[t]>Z[0]:
                Z[0] = -D[t]/E[t]; p = [t]; q = [t]
                while ~P[p[-1]]: p += [P[p[-1]]]
                while ~Q[q[-1]]: q += [Q[q[-1]]]
                Z[1] = [i+1 for i in q[:-1]+p[::-1]]
    print(*Z[1]); print(round(Z[0], 3))