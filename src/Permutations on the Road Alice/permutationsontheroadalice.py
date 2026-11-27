class FenwickTree:
    def __init__(self, n):
        self.ft = [0]*(n+1); self.n = n
    def add(self, idx, e):
        idx += 1
        while idx <= self.n: self.ft[idx] += e; idx += idx&(-idx)
    def get(self, idx):
        s, idx = 0, min(idx, self.n)
        while idx > 0: s += self.ft[idx]; idx -= idx&(-idx)
        return s

N, *A = map(int, open(0).read().split()); B = {e:i for i,e in enumerate(sorted(A))}
F = FenwickTree(N); Z = 0
for i, x in enumerate(A): k = B[x]; Z += (i*-~i//2-F.get(k+1))*(N-i); F.add(k, i+1)
print(Z)