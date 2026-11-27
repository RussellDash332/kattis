N, *P = map(int, open(0).read().split())
Q = []; B = [set() for _ in range(N)]
for i in range(N): p = P[i]; B[(i-p)%N].add(i); B[(i+p)%N].add(i)
for i in range(N):
    if not B[i]: print('no dance'); exit()
    if len(B[i])<2: Q += [i]
Z = ['']*N; O = [0]*N
for S in range(N):
    while Q:
        u = Q.pop()
        if O[u]: continue
        if not B[u]: print('no dance'); exit()
        i = B[u].pop(); p = P[i]; Z[i] = 'RL'[(i+p)%N==u]; O[u] = 1
        B[(i+p)%N].discard(i); B[(i-p)%N].discard(i)
        if len(B[v:=(i+p)%N]) == 1: Q += [v]
        if len(B[v:=(i-p)%N]) == 1: Q += [v]
    if Z[S]: continue
    i = S; p = P[i]; u = (i+p)%N
    if O[u]: continue
    Z[i] = 'L'; O[u] = 1; B[u].discard(i); B[v:=(i-p)%N].discard(i)
    if len(B[v]) == 1: Q += [v]
print(''.join(Z) if all(Z) else 'no dance')