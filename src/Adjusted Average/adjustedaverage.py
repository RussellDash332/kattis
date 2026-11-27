from bisect import *
N, K, X, *A = map(int, open(0).read().split())
A.sort(); S = sum(A); W = 10**18
cmp = lambda x: abs(x-X); P = {}
for i in range(N):
    for j in range(i):
        p = A[i]+A[j]
        if p not in P: P[p] = []
        P[p] += [(i, j)]
Q = sorted(P)
for L in range(K+1):
    T = S-(N-L)*X
    if L == 0: W = min(W, S/N, key=cmp)
    elif L == 1: W = min(W, (S-min(A, key=lambda x: abs(x-T)))/(N-1), key=cmp)
    elif L == 2: W = min(W, (S-min(P, key=lambda x: abs(x-T)))/(N-2), key=cmp)
    elif L == 3:
        for i in range(N):
            b = bisect_left(Q, T-A[i]); bl = b-1; br = b
            if b < len(Q) and Q[b] == T-A[i]:
                br += 1
                for j, k in P[Q[b]]:
                    if i!=j and i!=k: W = X; break
            if W == X: continue
            while br < len(Q):
                z = 0
                for j, k in P[Q[br]]:
                    if i!=j and i!=k: W = min(W, (S-A[i]-Q[br])/(N-3), key=cmp); z = 1; break
                if z: break
                br += 1
            while ~bl:
                z = 0
                for j, k in P[Q[bl]]:
                    if i!=j and i!=k: W = min(W, (S-A[i]-Q[bl])/(N-3), key=cmp); z = 1; break
                if z: break
                bl -= 1
    else:
        for u in range(len(Q)):
            for i, j in P[q:=Q[u]]:
                b = bisect_left(Q, T-q); bl = b-1; br = b
                if b < len(Q) and Q[b] == T-q:
                    br += 1
                    for k, l in P[Q[b]]:
                        if i!=k and i!=l and j!=k and j!=l: W = X; break
                if W == X: continue
                while br < len(Q):
                    z = 0
                    for k, l in P[Q[br]]:
                        if i!=k and i!=l and j!=k and j!=l: W = min(W, (S-q-Q[br])/(N-4), key=cmp); z = 1; break
                    if z: break
                    br += 1
                while ~bl:
                    z = 0
                    for k, l in P[Q[bl]]:
                        if i!=k and i!=l and j!=k and j!=l: W = min(W, (S-q-Q[bl])/(N-4), key=cmp); z = 1; break
                    if z: break
                    bl -= 1
print(abs(W-X))