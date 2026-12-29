import time, random, sys
t0 = time.time()
sys.path.insert(0, '.')
import main as M
print('wd build %.2fs' % (time.time() - t0), len(M.WD))
t0 = time.time()
print('sample:', M.solve([2,3,7,4,1,5,0,8,9,6,10,12,13,14,11,15]), '%.2fs' % (time.time() - t0))
random.seed(1)
GOAL = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,0]
NE = []
for i in range(16):
    ns = []; r, c = i // 4, i % 4
    for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
        rr, cc = r+dr, c+dc
        if 0 <= rr < 4 and 0 <= cc < 4: ns.append(rr*4+cc)
    NE.append(tuple(ns))
def sc(k):
    b = GOAL[:]; bi = 15; prev = -1
    for _ in range(k):
        n = random.choice([x for x in NE[bi] if x != prev])
        b[bi], b[n] = b[n], 0; prev = bi; bi = n
    return b
for k in (40, 100, 300, 1000):
    b = sc(k); t0 = time.time()
    print('sc', k, '->', M.solve(b), '%.2fs' % (time.time() - t0), flush=True)
