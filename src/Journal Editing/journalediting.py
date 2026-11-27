N = int(input()); B = 2**N-1
T = [[] for _ in range(N)]
for u in range(N):
    for _ in range(int(input())):
        c, _, *k = map(int, input().split()); b = 0
        for i in k: b |= 1<<i
        T[u] += [(c, b)]
D = [0]+[10**9]*B
for bm in range(-~B):
    un = B-bm
    while un:
        u = un&-un; un ^= u
        for c, b in T[u.bit_length()-1]:
            if bm&b == b: D[bm|u] = min(D[bm|u], D[bm]+c)
print(min(D[1::2]))