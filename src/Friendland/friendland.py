import sys; input = sys.stdin.readline
from random import *
N, Q = map(int, input().split())
G = [[] for _ in range(N)]; B = [-1]*N
for _ in range(N-1): u, v = map(int, input().split()); G[u-1] += [v-1]; G[v-1] += [u-1]
for _ in range(N//2): u, v = map(int, input().split()); B[u-1], B[v-1] = v-1, u-1

root = 0
tin = [0]*N
tout = [0]*N
L = (N-1).bit_length()+1
jmp = [[-1]*L for _ in range(N)]
H = [0]*N
for i in range(N):
    if i<B[i]: H[i] = H[B[i]] = getrandbits(67)
P = [0]*N
stk = [(root, root, T:=0)]
while stk:
    u, p, b = stk.pop()
    if b: tout[u] = (T:=T+1)
    else:
        tin[u] = (T:=T+1); stk.append((u, p, 1)); jmp[u][0] = p; P[u] = H[u] if u == root else P[p]^H[u]
        for i in range(1, L): jmp[u][i] = jmp[jmp[u][i-1]][i-1]
        for v in G[u]:
            if v != p: stk.append((v, u, 0))

def lca(a, b):
    if tin[a] <= tin[b] < tout[b] <= tout[a]: return a
    if tin[b] <= tin[a] < tout[a] <= tout[b]: return b
    for i in range(L-1, -1, -1):
        j = jmp[a][i]
        if tin[j] > tin[b] or tout[b] > tout[j]: a = j
    return jmp[a][0]

for _ in range(Q): u, v = map(int, input().split()); u -= 1; v -= 1; w = lca(u, v); print(':'+'()'[P[u]^P[v]^H[w]<1])