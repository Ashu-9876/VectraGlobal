import numpy as np
import matplotlib.pyplot as plt
from shapely.geometry import Polygon

v = np.array([(9.05,7.76),(12.5,3.0),(10.0,0.0),(5.0,0.0),(2.5,3.0)])
e = np.roll(v,-1,axis=0)-v
x,y=v[:,0],v[:,1]
a=0.5*abs(np.dot(x,np.roll(y,-1))-np.dot(y,np.roll(x,-1)))
p=Polygon(v)
edge=np.linalg.norm(e,axis=1)
ang=[]
for i in range(len(v)):
    u=v[i]-v[i-1]
    w=v[(i+1)%len(v)]-v[i]
    c=np.dot(u,w)/(np.linalg.norm(u)*np.linalg.norm(w))
    ang.append(np.degrees(np.arccos(np.clip(c,-1,1))))
cv=all(t<180 for t in ang)
cen=v.mean(axis=0)
print("Shoelace Area:",a)
print("Shapely Area:",p.area)
print("Edges:",edge)
print("Angles:",ang)
print("Convex:",cv)
print("Centroid:",cen)
print("Centroid Shapely:",(p.centroid.x,p.centroid.y))
plt.fill(v[:,0],v[:,1],color='lightblue',alpha=0.6,edgecolor='black')
for i,(xx,yy) in enumerate(v): plt.text(xx,yy,f"V{i+1}",ha='right')
plt.scatter(*cen,color='red');plt.text(cen[0],cen[1],"Centroid",color='red')
for i,(xx,yy) in enumerate(v): plt.text(xx+0.2,yy+0.2,f"{ang[i]:.1f}°",fontsize=8,color='purple')
plt.axis('equal');plt.show()
