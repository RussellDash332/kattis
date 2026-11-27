I=lambda:map(int,input().split());N,M=I();D=[1]*-~N;G=[[]for _ in D]
for _ in'.'*M:a,b=I();G[a]+=b,
for u in range(N+1):
 for v in G[u]:D[v]=max(D[v],D[u]+1)
print(max(D))