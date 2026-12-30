import numpy as np,cv2,os
Z=np.load('poz.npz'); M,C,X,f=Z['M'],Z['C'],Z['X'],float(Z['f']); kare=Z['kare']; TUM=sorted(os.listdir('ham'))
def prj(i,P): q=(M[i]@(P-C[i]).T).T; return np.c_[f*q[:,0]/q[:,2]+640,f*q[:,1]/q[:,2]+360],q[:,2]
# cakil zemin poligonu (ilk ve son karede)
S=set()
for i,pol in ((0,[(560,700),(690,520),(840,520),(1180,640),(1270,715)]),(len(kare)-1,[(120,700),(560,600),(560,520),(780,500),(960,540),(1050,700)])):
    u,d=prj(i,X); 
    for j in range(len(X)):
        if d[j]>0 and cv2.pointPolygonTest(np.int32(pol),tuple(map(float,u[j])),False)>0: S.add(j)
G=X[list(S)]; print('zemin nokta',len(G)); rs=np.random.RandomState(1); eniyi=(0,)
yay=np.linalg.norm(C[0]-np.median(G,0))
for _ in range(3000):
    a=G[rs.choice(len(G),3,False)]; n=np.cross(a[1]-a[0],a[2]-a[0]); l=np.linalg.norm(n)
    if l<1e-9: continue
    n/=l; k=np.abs((G-a[0])@n)<yay*.006
    if k.sum()>eniyi[0]: eniyi=(k.sum(),k)
g=G[eniyi[1]]; c=g.mean(0); n=np.linalg.svd(g-c)[2][2]; n*=np.sign((C[0]-c)@n); h=(C-c)@n; print('uyan',eniyi[0],'yukseklik',h[0],h[-1]); s=7.8/h[0]
ileri=M[0][2]; y=ileri-(ileri@n)*n; y/=np.linalg.norm(y); x=np.cross(y,n); Rw=np.stack([x,y,n]); o=C[0]-h[0]*n
D=lambda P:(Rw@((P-o).T)).T*s
Cw=D(C); Mw=np.array([m@Rw.T for m in M]); np.savez('dunya.npz',C=Cw,M=Mw,f=f,kare=kare,X=D(X)); print(Cw[0],Cw[-1])
def pw(i,P): q=(Mw[i]@(P-Cw[i]).T).T; return np.c_[f*q[:,0]/q[:,2]+640,f*q[:,1]/q[:,2]+360],q[:,2]
def yer(i,px,py): d=Mw[i].T@np.array([(px-640)/f,(py-360)/f,1]); t=-Cw[i][2]/d[2]; return Cw[i]+d*t
if __name__=='__main__':
    B=yer(0,880,600); print('taban',B)
    for i in (0,50,100,150):
        im=cv2.imread('ham/'+TUM[kare[i]])
        for a in range(-20,21,2):
            for u,v in (((a,0,0),(a,60,0)),((-20,a+22,0),(20,a+22,0))):
                L=np.linspace(u,v,60); q,d=pw(i,L); 
                for k in range(59):
                    if d[k]>1 and d[k+1]>1: cv2.line(im,tuple(np.int32(q[k])),tuple(np.int32(q[k+1])),(0,255,255),1,cv2.LINE_AA)
        q,d=pw(i,np.array([B,B+[0,0,10],B+[12,0,10]])); cv2.polylines(im,[np.int32(q)],False,(0,0,255),3); cv2.imwrite(f'g{i}.jpg',im)
