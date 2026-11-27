tc = 0
while 1:
    try: N = int(input()); tc += 1
    except: break
    R = [[*map(int, input().split())] for _ in range(N)]
    print(f'Office #{tc}:'); A = []
    for bm in range(1<<N):
        mx = my = 0; Mx = My = 10000
        for i, (x, y, s) in enumerate(R):
            if bm&(1<<i): mx = max(mx, x); my = max(my, y); Mx = min(Mx, x+s); My = min(My, y+s)
        A += max(Mx-mx, 0)*max(My-my, 0),
    for i in range(N):
        b = 1<<i
        for s in range(1<<N):
            if s&b<1: A[s] -= A[s|b]
    for _ in range(int(input())):
        qx, qy = map(int, input().split()); bm = 0
        for i, (x, y, s) in enumerate(R):
            if x<=qx<x+s and y<=qy<y+s: bm |= 1<<i
        print(A[bm])