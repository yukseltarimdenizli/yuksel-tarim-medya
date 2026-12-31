# poligon -> sisirilmis (hacimli) ucgen ag
import json,numpy as np
from shapely.geometry import Polygon,Point,MultiPoint
from shapely import contains_xy,distance,points
from scipy.spatial import Delaunay
cr2=lambda a,b:a[...,0]*b[...,1]-a[...,1]*b[...,0]
D=json.load(open('yz/basak.json')); O={}
def ag(P,DD,h,ad,adim=2.6):
    g=Polygon(P).buffer(0); g=max(g.geoms,key=lambda q:q.area) if g.geom_type!='Polygon' else g; e=g.exterior; n=int(e.length/2.0); B=np.array([e.interpolate(i/n,normalized=True).coords[0] for i in range(n)]); K=np.array(e.coords)[:-1]
    a=np.array([e.project(Point(*q)) for q in K]); 
    # keskin koseleri koru
    kos=[q for i,q in enumerate(K) if abs(cr2(K[i]-K[i-1],K[(i+1)%len(K)]-K[i]))/(np.hypot(*(K[i]-K[i-1]))*np.hypot(*(K[(i+1)%len(K)]-K[i]))+1e-9)>.35]
    S=sorted([(e.project(Point(*q)),tuple(q)) for q in [*B,*kos]]); B=[S[0][1]]
    for s,q in S[1:]:
        if np.hypot(q[0]-B[-1][0],q[1]-B[-1][1])>.5: B.append(q)
    B=np.array(B); L=[B]
    for d in (.5,1.2,2.2,3.6,5.4):
        q=g.buffer(-d)
        for w in ([q] if q.geom_type=='Polygon' else list(q.geoms)):
            if w.is_empty or w.exterior.length<4: continue
            m=max(4,int(w.exterior.length/2.4)); L.append(np.array([w.exterior.interpolate(i/m,normalized=True).coords[0] for i in range(m)]))
    x0,y0,x1,y1=g.bounds; X,Y=np.meshgrid(np.arange(x0,x1,adim),np.arange(y0,y1,adim)); X=X+(np.arange(X.shape[0])%2)[:,None]*adim/2; q=np.c_[X.ravel(),Y.ravel()]; q=q[contains_xy(g.buffer(-6.6),q[:,0],q[:,1])]; V=np.concatenate(L+[q]); T=Delaunay(V).simplices; c=V[T].mean(1); T=T[contains_xy(g,c[:,0],c[:,1])]
    u=V[T]; al=cr2(u[:,1]-u[:,0],u[:,2]-u[:,0]); T=T[np.abs(al)>1e-4]; al=al[np.abs(al)>1e-4]; T[al<0]=T[al<0][:,::-1]
    d=distance(e,points(V)); d[:len(B)]=0; z=h*np.sqrt(np.clip(1-(1-np.clip(d/DD,0,1))**2,0,1)); O[ad+'_v']=np.c_[V,z]; O[ad+'_f']=T; O[ad+'_n']=len(B)
YP=sorted(D['yaprak'],key=lambda P:min(P,key=lambda p:p[1])[1])
for i,P in enumerate(YP): ag(P,15,9.5,f'y{i}'); O[f'y{i}_p']=np.array(min(P,key=lambda p:p[1])); O[f'y{i}_u']=np.array(max(P,key=lambda p:p[1]))
for i,Ps in enumerate(D['ok']): ag(max(Ps,key=lambda P:Polygon(P).buffer(0).area),9,8,f'o{i}',3.4)
np.savez('yz/ag.npz',**O); print({k:v.shape for k,v in O.items() if k[0]=='y' and k.endswith('_v')},len(D['ok']))
