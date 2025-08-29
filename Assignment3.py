import matplotlib.pyplot as plt, matplotlib.patches as p
import numpy as np

def pyramid(a,d):
    h=np.sqrt(3)/2*a
    f,ax=plt.subplots()
    for r in range(d):
        for k in range(r+1):
            x=k*a/2-r*a/2; y=-r*h
            pts=[(x,y),(x+a/2,y+h),(x+a,y)] if r%2==0 else [(x,y+h),(x+a/2,y),(x+a,y+h)]
            ax.add_patch(p.Polygon(pts,color=('orange' if r%2==0 else 'cyan'),ec='k'))
    ax.set_aspect('equal'); plt.show()

pyramid(2,5)
