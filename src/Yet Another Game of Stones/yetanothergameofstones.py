import sys; input = sys.stdin.readline
for _ in range(int(input())):
    N = int(input()); C = []; D = []; E = []; F = []; X = 0
    for a, b in zip(map(int, input().split()), map(int, input().split())):
        if b<1: X ^= a; F += [a]
        elif b<2 and a>1: X ^= a; C += [a]
        elif b>1: D += [a]
        else: X ^= a; E += [a]
    if D: print('BAolbi c e'[len(D)==1>len(C)==X==D[0]%2::2])
    elif C: print('BAolbi c e'[len(C)==1>X^C[0]^(1-C[0]%2)::2])
    else: print('BAolbi c e'[any(X^a<a for a in F) or X==1==any(E)::2])