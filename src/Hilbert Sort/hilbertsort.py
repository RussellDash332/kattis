N, S = map(int, input().split()); Z = []
for _ in range(N):
    x, y = map(int, input().split()); z = 0; ox, oy = x, y; lx = ly = 0; rx = ry = S
    for _ in range(30):
        mx = lx+rx; my = ly+ry; x *= 2; y *= 2; lx *= 2; ly *= 2; rx *= 2; ry *= 2
        if x < mx and y < my: z = 10*z+1; x, y, lx, ly, rx, ry = y, x, ly, lx, my, mx
        elif x < mx and y > my: z = 10*z+2; rx, ly = mx, my
        elif y > my: z = 10*z+3; lx, ly = mx, my
        else: z = 10*z+4; x, y, lx, ly, rx, ry = lx+rx-y, ly+ry-x, lx+rx-my, ly+ry-rx, lx+rx-ly, ly+ry-mx
    Z += [(z, ox, oy)]
for _, *p in sorted(Z): print(*p)