# dedenin kalemi sahanin topragina yazar, yazidan filizler yukselir. ciz(t) -> 720x1280 kare
import cv2,numpy as np,math
from PIL import Image,ImageDraw,ImageFont
from skimage.morphology import skeletonize
from scipy.ndimage import distance_transform_edt
from scipy.spatial import cKDTree
W,H=720,1280; SB='/home/claude/film/sb/'; CW,CH=1500,760; ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
Q=np.float32([(62,838),(520,838),(648,1128),(-2,1128)]); HM=cv2.getPerspectiveTransform(np.float32([(0,0),(CW,0),(CW,CH),(0,CH)]),Q)
fo=lambda s:ImageFont.truetype(SB+'cv-tam.ttf',s)
SAT=[('Çiftçi',(190,-10),330),('bekletilmez',(50,330),330)]; T0,T1=.45,4.15
yol=[];maske=np.zeros((CH,CW),np.float32)
def sirala(sk):
    P=np.argwhere(sk)[:,::-1].astype(float); 
    if len(P)==0: return P
    n,lb=cv2.connectedComponents(sk.astype(np.uint8),connectivity=8); K=[]
    for i in range(1,n):
        p=np.argwhere(lb==i)[:,::-1].astype(float); K.append(p)
    K.sort(key=lambda p:-len(p)); O=[]
    for p in K: # govde once, nokta/cengel sonra
        tr=cKDTree(p); kom=np.array([len(q) for q in tr.query_ball_point(p,1.5)]); uc=p[kom<=2] if (kom<=2).any() else p; i=int(np.where((p==uc[np.argmin(uc[:,0]*1.0+uc[:,1]*.35)]).all(1))[0][0]); kal=np.ones(len(p),bool); s=p[i]; yn=np.zeros(2)
        while kal.any():
            d=np.hypot(*(p-s).T); d[~kal]=1e9; yk=d<2.9
            if (yk&kal).any(): sk_=d-1.2*((p-s)@yn)/np.maximum(d,1e-6); sk_[~(yk&kal)]=1e9; j=int(np.argmin(sk_))
            else: j=int(np.argmin(d))
            v=p[j]-s; yn=.7*yn+.3*v/max(1e-6,np.hypot(*v)); s=p[j]; kal[j]=False; kal&=~(np.hypot(*(p-s).T)<1.1); O.append(s)
    return np.array(O)
for s,(x,y),fs in SAT:
    f=fo(fs)
    for i,c in enumerate(s):
        im=Image.new('L',(CW,CH)); ImageDraw.Draw(im).text((x+f.getlength(s[:i+1])-f.getlength(c),y),c,font=f,fill=255); a=np.asarray(im)>128; sk=skeletonize(a); maske=np.maximum(maske,np.asarray(im).astype(np.float32)/255); o=sirala(sk); yol.append(o)
# hiz: harf arasi kucuk duraklama
Z=[];X=[];tt=0
for k,o in enumerate(yol):
    st=np.r_[0,np.hypot(*np.diff(o,axis=0).T)]; st=np.where(st>6,st*.45,st); Z.append(tt+np.cumsum(st)); tt=Z[-1][-1]+34+(130 if k==len(SAT[0][0])-1 else 0); X.append(o)
Z=np.concatenate(Z)/tt*(T1-T0)+T0; X=np.concatenate(X); d,ix=cKDTree(X).query(np.argwhere(np.ones((CH,CW)))[:,::-1]); zam=Z[ix].reshape(CH,CW)
kal=cv2.dilate((maske>.5).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))).astype(np.float32)
R=np.random.RandomState(4); gur=cv2.GaussianBlur(R.rand(CH,CW).astype(np.float32),(0,0),2.2); gur=(gur-gur.mean())/gur.std()
kal=(cv2.GaussianBlur(kal,(0,0),4)+gur*.07>.5).astype(np.float32)
tx=np.interp(np.linspace(0,8,961),Z,X[:,0]); ty=np.interp(np.linspace(0,8,961),Z,X[:,1]); g=np.exp(-np.linspace(-2,2,11)**2); g/=g.sum(); tx=np.convolve(np.pad(tx,5,'edge'),g,'valid'); ty=np.convolve(np.pad(ty,5,'edge'),g,'valid')
def ekran(p): q=HM@np.array([p[0],p[1],1.]); return q[:2]/q[2]
KL=np.asarray(Image.open(SB+'yz/kalem.png')).astype(np.float32); KL=KL.copy(); KL[...,:3]*=KL[...,3:]/255; UC=[float(v) for v in open(SB+'yz/kalem.txt').read().split()][:2]
FL=[]
for n in range(7): q=np.asarray(Image.open(SB+f'yz/f{n}.png')).astype(np.float32).copy(); q[...,:3]*=q[...,3:]/255; FL.append(q)
KOK=(100,136) # sprite kok noktasi
# filiz yerleri: iskelet boyunca
N=[];son=None
for p,z in zip(X,Z):
    if son is None or np.hypot(*(p-son))>10.5: 
        for _ in range(2): N.append((p[0]+R.normal(0,4.2),p[1]+R.normal(0,4.2),z,R.randint(7),R.uniform(.75,1.25),R.rand(),R.uniform(.82,1.12)))
        son=p
N=[(*ekran(n[:2]),*n[2:]) for n in N]; N.sort(key=lambda q:q[1])
TZ=[(R.uniform(0,1),R.uniform(-1,1),R.uniform(1.5,4.5),R.uniform(.5,2.6),R.uniform(1,2.8)) for _ in range(900)]
BG=cv2.addWeighted(cv2.resize(cv2.imread('/home/claude/film/final/basak/bg4.png'),(W*2,H*2),interpolation=cv2.INTER_AREA),.78,cv2.resize(cv2.imread('/home/claude/film/yv/015.jpg'),(W*2,H*2),interpolation=cv2.INTER_CUBIC),.22,0)
D2=np.diag([2.,2.,1.])
def kalem_yer(t):
    i=min(960,max(0,t/8*960)); a=int(i); b=min(960,a+1); p=(tx[a]+(tx[b]-tx[a])*(i-a),ty[a]+(ty[b]-ty[a])*(i-a)); return ekran(p)
def ciz(t,ham=False):
    f=BG.astype(np.float32)
    # oyulan yazi
    m=(kal*np.clip((t-zam)/.05,0,1)).astype(np.float32)
    if t>T0:
        y=cv2.GaussianBlur(m,(0,0),3.2); dx=cv2.Sobel(y,cv2.CV_32F,1,0,ksize=3)*1.5; tm=np.clip(cv2.GaussianBlur(m,(0,0),10)*1.5-m,0,1)*(1+.4*gur).clip(0,2)
        A=np.dstack([m,dx,tm]).astype(np.float32); A=cv2.warpPerspective(A,D2@HM,(W*2,H*2),flags=cv2.INTER_AREA); m2,dx2,t2=A[...,0:1],A[...,1:2],A[...,2:3]
        f=f*(1-m2*.93)+(f*.34+np.array([30,44,60]))*m2*.93; f*=1+np.clip(t2,0,1)*.07; f*=1-np.clip(dx2,-.30,.8)*.55
    # filizler
    ay=ss(T1-1.0,T1-.2,t)
    if t>T0+1.0:
        gl=np.zeros((H*2,W*2),np.float32); L=[]
        for x,y,z,n,b,r,pr in N:
            bs=max(z+1.0,2.3+(z-T0)*.62)+r*.45; q=(t-bs)/.9
            if q<=0: continue
            q=min(1,q); e=1-(1-q)**3; e=e*(1+.12*math.sin(q*math.pi)); pers=.55+.45*(y-838)/290; s=.35*b*pers*e
            sal=math.sin(t*2.2+x*.02)*.05; L.append((x*2,y*2,n,s,sal,pr,e)); cv2.line(gl,(int(x*2),int(y*2)),(int(x*2-56*pers*b*e),int(y*2-5*pers*e)),1,max(2,int(9*pers*e)),cv2.LINE_AA)
        gl=cv2.GaussianBlur(gl,(0,0),2.4)[...,None]; f*=1-gl*np.array([.38,.45,.50])
        for x,y,n,s,sal,pr,e in L:
            k=FL[n]; bw=int(200*s)+3; x0,y0=int(x-KOK[0]*s)-1,int(y-KOK[1]*s)-1
            if x0<0 or y0<0 or x0+bw>W*2 or y0+bw>H*2: continue
            M=np.float32([[s,sal*s,x-x0-KOK[0]*s-sal*s*KOK[1]],[0,s,y-y0-KOK[1]*s]]); q=cv2.warpAffine(k,M,(bw,bw),flags=cv2.INTER_AREA); a=q[...,3:]/255; f[y0:y0+bw,x0:x0+bw]=f[y0:y0+bw,x0:x0+bw]*(1-a)+q[...,2::-1]*pr*a**0
    # toz + kalem
    gir=ss(0,T0,t); cik=ss(T1+.02,T1+.75,t)
    if cik<1:
        p=kalem_yer(t); v=kalem_yer(t+.03)-kalem_yer(t-.03); kal_=(1-gir)*230+cik*420; px,py=p[0]+cik*150,p[1]-kal_; olc=.50*(.80+.2*(p[1]-838)/290)*2; ac=math.radians(np.clip(v[0]*.10,-4,4)+3*math.sin(t*5))
        # golge (gunes sagda, golge sola)
        g=np.zeros((H*2,W*2),np.float32); gx,gy=(p[0]-kal_*1.1)*2,(p[1]-kal_*.05)*2; cv2.fillPoly(g,[np.int32([(gx,gy),(gx-180,gy-34),(gx-900,gy-92),(gx-900,gy-30),(gx-180,gy+2)])],1,cv2.LINE_AA); g=cv2.GaussianBlur(g,(0,0),4+kal_*.03)[...,None]; f*=1-g*np.array([.42,.48,.52])*(1-cik)*gir
        if T0<t<T1+.5:
            for a,b,hz,yk,by in TZ:
                yas=(t*1.6+a*7)%1.0; tb=t-yas*.62
                if not T0<tb<T1: continue
                o=kalem_yer(tb); xx=o[0]+b*46*yas**.7; yy=o[1]-yk*34*yas+120*yas*yas*.8; 
                if yy>o[1]+8: continue
                c=.75+.4*a; cv2.circle(f,(int(xx*2),int(yy*2)),int(by*1.7),(118*c,140*c,160*c),-1,cv2.LINE_AA)
        c,s=math.cos(ac)*olc,math.sin(ac)*olc; M=np.float32([[c,-s,px*2-(c*UC[0]-s*UC[1])],[s,c,py*2-(s*UC[0]+c*UC[1])]]); k=cv2.warpAffine(KL,M,(W*2,H*2),flags=cv2.INTER_AREA); a=k[...,3:]/255*min(1,gir*3); f=f*(1-a)+k[...,2::-1]*min(1,gir*3)
    f=f.clip(0,255).astype(np.uint8); z=1.0+.13*ss(0,6.5,t)+.05*ss(3.5,7.5,t); cx,cy=.5-.03*(z-1)/.18,.5+.24*(z-1)/.18; w=W*2/z; hh=H*2/z; x0=min(max(cx*W*2-w/2,0),W*2-w); y0=min(max(cy*H*2-hh/2,0),H*2-hh)
    return cv2.warpAffine(f,np.float32([[1080/w,0,-x0*1080/w],[0,1080/w,-y0*1080/w]]),(1080,1920),flags=cv2.INTER_AREA)
if __name__=='__main__':
    import sys
    L=[cv2.resize(ciz(float(a)),(432,768)) for a in sys.argv[1:]]; cv2.imwrite('/tmp/yz.jpg',np.hstack(L)); cv2.imwrite('/tmp/yz1.jpg',ciz(6.8))
