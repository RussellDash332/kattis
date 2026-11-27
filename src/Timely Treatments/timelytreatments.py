from heapq import *
H = []; T = 0
for t, d in sorted(([*map(int, input().split())] for _ in range(int(input()))), key=lambda x: x[1]):
    T += t; heappush(H, -t)
    if T > d: T += heappop(H)
print(len(H))