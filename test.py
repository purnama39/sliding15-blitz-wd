import random, time, subprocess, sys
random.seed(7)
GOAL = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,0]
NE = []
for i in range(16):
    ns=[]; r,c=i//4,i%4
    for dr,dc in((1,0),(-1,0),(0,1),(0,-1)):
        rr,cc=r+dr,c+dc
        if 0<=rr<4 and 0<=cc<4: ns.append(rr*4+cc)
    NE.append(tuple(ns))

def md(board):
    s=0
    for pos,t in enumerate(board):
        if t==0: continue
        g=t-1
        s+=abs(pos//4-g//4)+abs(pos%4-g%4)
    return s

def ida_md(board, limit):
    # plain MD-only IDA* iterative, returns optimal or None if > limit nodes
    import sys
    sys.setrecursionlimit(100000)
    b=board[:]
    bi=b.index(0)
    def dfs(bi,g,bound,prev):
        h=md(b)
        f=g+h
        if f>bound: return f
        if h==0: return -1
        best=10**9
        for n in NE[bi]:
            if n==prev: continue
            t=b[n]
            b[bi],b[n]=t,0
            r=dfs(n,g+1,bound,bi)
            b[n],b[bi]=t,0
            if r==-1: return -1
            if r<best: best=r
        return best
    bound=md(b)
    while True:
        r=dfs(bi,0,bound,-1)
        if r==-1: return bound
        if r>40: return None
        bound=r

def scramble(k):
    b=GOAL[:]; bi=15; prev=-1
    for _ in range(k):
        opts=[n for n in NE[bi] if n!=prev]
        n=random.choice(opts)
        b[bi],b[n]=b[n],0
        prev=bi; bi=n
    return b

sys.path.insert(0,'.')
import main as M

cases=[]
for k in list(range(1,25))*6:
    cases.append((k,scramble(k)))
fails=0
for k,b in cases:
    got=M.solve(b)
    exp=ida_md(b,40)
    if exp is None: continue
    if got!=exp:
        fails+=1
        print("MISMATCH k=",k,b,"got",got,"exp",exp)
print("checked with known-opt:",sum(1 for k,b in cases if ida_md(b,40) is not None),"fails",fails)
# timing on harder scrambles
for k in (60,120,200,400):
    b=scramble(k)
    t0=time.time()
    r=M.solve(b)
    print("scramble",k,"->",r,"in %.2fs"%(time.time()-t0))
