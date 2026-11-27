N, M = map(int, input().split())
D = [[0]*(N//2+1) for _ in range(N+1)]
D[N][0] = 1
for i in range(N-1, -1, -1):
    for b in range(min(i, N-i, N//2)+1): D[i][b] = (D[i+1][b+1] if b<N//2 else 0)+(D[i+1][b-1] if b else 0)
Z = []; b = 0
for i in range(N):
    x = D[i+1][b+1] if b<N//2 else 0
    if M <= x: Z.append('('); b += 1
    else: M -= x; Z.append(')'); b -= 1
print(''.join(Z))