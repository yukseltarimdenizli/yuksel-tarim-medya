import pycolmap,numpy as np,cv2,os,glob
best=max(glob.glob('sfm/*/'),key=lambda d:pycolmap.Reconstruction(d).num_reg_images()); R=pycolmap.Reconstruction(best); f=list(R.cameras.values())[0].params[0]; K=np.array([[f,0,640],[0,f,360],[0,0,1]])
TUM=sorted(os.listdir('ham')); G={n:cv2.imread('ham/'+n,0) for n in TUM}; KF={}
for im in R.images.values():
    p2=[];p3=[]
    for p in im.points2D:
        if p.has_point3D():
            q=R.points3D[p.point3D_id]
            if q.error<1.2 and q.track.length()>=3: p2.append(p.xy);p3.append(q.xyz)
    KF[im.name]=(np.float32(p2),np.float64(p3))
print(len(KF),sorted(KF)[0],sorted(KF)[-1])
idx={n:i for i,n in enumerate(TUM)}; ks=sorted(KF); a,b=idx[ks[0]],idx[ks[-1]]; P={}
for i in range(a,b+1):
    A=[];B=[]
    for k in ks:
        d=abs(idx[k]-i)
        if d>7: continue
        p2,p3=KF[k]
        if d==0: q=p2; st=np.ones(len(p2),bool)
        else:
            q=p2.reshape(-1,1,2).copy(); st=np.ones(len(p2),bool); s=1 if i>idx[k] else -1; prev=G[k]
            for j in range(idx[k]+s,i+s,s):
                q2,ok,er=cv2.calcOpticalFlowPyrLK(prev,G[TUM[j]],q,None,winSize=(21,21),maxLevel=3); st&=(ok.ravel()==1); q=q2; prev=G[TUM[j]]
            q=q.reshape(-1,2)
        A.append(q[st]);B.append(p3[st])
    A=np.concatenate(A);B=np.concatenate(B); ok,r,t,inl=cv2.solvePnPRansac(B,A.astype(np.float64),K,None,reprojectionError=1.6,iterationsCount=300,flags=cv2.SOLVEPNP_EPNP); inl=inl.ravel(); r,t=cv2.solvePnPRefineLM(B[inl],A[inl].astype(np.float64),K,None,r,t); e=np.linalg.norm(cv2.projectPoints(B[inl],r,t,K,None)[0].reshape(-1,2)-A[inl],axis=1).mean(); M=cv2.Rodrigues(r)[0]; P[i]=(M,(-M.T@t).ravel(),len(inl),e)
C=np.array([P[i][1] for i in P]); print('err',np.mean([P[i][3] for i in P]),'inl',min(P[i][2] for i in P)); d=np.linalg.norm(np.diff(C,axis=0),axis=1); print('adim',d.min(),d.max(),'yol',np.linalg.norm(C[-1]-C[0]))
np.savez('poz.npz',kare=np.array(list(P)),M=np.array([P[i][0] for i in P]),C=C,f=f,X=np.array([p.xyz for p in R.points3D.values() if p.error<1.2 and p.track.length()>=3]))
