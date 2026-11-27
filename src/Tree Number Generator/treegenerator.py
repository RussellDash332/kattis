import sys; input = sys.stdin.readline
N, M, Q = map(int, input().split())
G = [[] for _ in range(N)]
for _ in range(N-1): a, b = map(int, input().split()); G[a-1] += [b-1]; G[b-1] += [a-1]
V = [int(input()) for _ in range(N)]
root = 0

tin = [0]*N
tout = [0]*N
L = (N-1).bit_length()+1
P = [p:=1]+[p:=p*10%M for _ in range(2*N)]
F = [[V[i]%M]*L for i in range(N)]
B = [[V[i]%M]*L for i in range(N)]
jmp = [[-1]*L for _ in range(N)]
D = [0]*N

stk = [(root, root, T:=0)]
while stk:
    u, p, b = stk.pop()
    if b: tout[u] = (T:=T+1)
    else:
        tin[u] = (T:=T+1); stk.append((u, p, 1)); jmp[u][0] = p
        for i in range(1, L): jmp[u][i] = jmp[q:=jmp[u][i-1]][i-1]; F[u][i] = (F[u][i-1]*P[1<<(i-1)]+F[q][i-1])%M; B[u][i] = (B[q][i-1]*P[1<<(i-1)]+B[u][i-1])%M
        for v in G[u]:
            if v != p: D[v] = D[u]+1; stk.append((v, u, 0))

for _ in range(Q):
    a, b = map(int, input().split()); a -= 1; b -= 1; u, v = a, b
    if tin[a] <= tin[b] < tout[b] <= tout[a]: w = a
    elif tin[b] <= tin[a] < tout[a] <= tout[b]: w = b
    else:
        for i in range(L-1, -1, -1):
            j = jmp[a][i]
            if j >= 0 and not (tin[j] <= tin[b] < tout[b] <= tout[j]): a = j
        w = jmp[a][0]
    x = u; d = D[x]-D[w]; A = 0
    for i in range(L):
        if d>>i&1: A = (A*P[1<<i]+F[x][i])%M; x = jmp[x][i]
    x = b; d = D[v]-D[w]; C = k = 0
    for i in range(L-1, -1, -1):
        if d>>i&1: C = (B[x][i]*P[k]+C)%M; k += 1<<i; x = jmp[x][i]
    sys.stdout.write(str((A*P[d:=D[b]-D[w]+1]+V[w]*P[d-1]+C)%M)+'\n')