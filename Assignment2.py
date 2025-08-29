import matplotlib.pyplot as plt, matplotlib.patches as p
import numpy as np

def tiling(m,n):
    col={1:'red',2:'blue',3:'yellow',4:'green'}
    used={k:0 for k in col}; g=np.zeros((m,n))
    x,y=m//2,n//2; step=0
    while step<max(m,n):
        for dx,dy in [(1,0),(0,1),(-1,0),(0,-1)]:
            for _ in range(step if dx==0 else step+1):
                for s in [4,3,2,1]:
                    if x+s<=m and y+s<=n and np.all(g[x:x+s,y:y+s]==0):
                        g[x:x+s,y:y+s]=s; used[s]+=1; break
                x,y=x+dx,y+dy
        step+=2
    f,a=plt.subplots()
    for i in range(m):
        for j in range(n):
            s=int(g[i,j])
            if s: a.add_patch(p.Rectangle((j,i),1,1,fc=col[s],ec='k'))
    a.set_xlim(0,n); a.set_ylim(0,m); a.set_aspect('equal'); plt.show()
    print(used)

tiling(10,10)
