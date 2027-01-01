# yem karma: yukaridan dokulen saman telleri, on kenarin arkasinda kazana iner
import cv2,numpy as np,math,sys,os
W,H=1080,1920; D='/home/claude/film/final/izel/'; S=1.5; OX,OY=-52,470
def zemin():
    p=D+'zemin.png'
    if os.path.exists(p): return cv2.imread(p).astype(np.float32)
    im=cv2.imread('/home/claude/film/ur/iz8t_1_4x.png').astype(np.float32); k=4
    # kosedeki ilan no ve kucuk logo: yanindaki ayni dokudan kapat
    def yama(x,y,w,h,dx,dy,yum=10):
        x,y,w,h,dx,dy=[int(v*k) for v in (x,y,w,h,dx,dy)]; m=np.zeros(im.shape[:2],np.float32); m[max(0,y):y+h,max(0,x):x+w]=1; m=cv2.GaussianBlur(cv2.dilate(m,np.ones((yum*2+1,)*2)),(0,0),yum/1.6)[...,None]; sh=np.roll(im,(-dy,-dx),(0,1)); im[:]=im*(1-m)+sh*m
    yama(0,0,70,14,95,0); yama(0,502,108,98,128,-4)
    s=cv2.resize(im,(1200,900),interpolation=cv2.INTER_AREA); T=np.zeros((H,W,3),np.float32); T[OY:OY+900]=s[:,-OX:-OX+W]
    u=cv2.GaussianBlur(s[:60].mean(0,keepdims=True),(0,0),160)[:,-OX:-OX+W]; u=np.repeat(u.mean(1,keepdims=True)*.5+u*.5,1,0)
    for y in range(OY+70):
        q=max(0,(OY-y)/OY); c=u[0]*np.array([1-.16*q,1-.34*q,1-.52*q]); a=min(1,max(0,(y-OY)/70)); T[y]=T[y]*a+c*(1-a)
    a_=s[-50:].mean(0,keepdims=True)[:,-OX:-OX+W]; a_=cv2.GaussianBlur(a_,(0,0),120); y0=OY+900; r=np.random.RandomState(1); n=H-y0
    ds=s[-112:,-OX:-OX+W]; du=cv2.GaussianBlur(ds,(0,0),45); do=(ds-du).clip(-9,9); kt=np.vstack([do[::-1],do,do[::-1,::-1],do[:,::-1]]*2)[:n]; T[y0:]=a_+kt*np.linspace(1,.75,n)[:,None,None]
    for i in range(60): q=i/60; T[y0+i]=(du[::-1][i])*(1-q)+a_[0]*q+kt[i]
    cv2.imwrite(p,T.clip(0,255)); return T
KEN=np.float32([(258,154),(262,149),(275,145.5),(300,138),(325,133.5),(350,131.5),(375,130.5),(400,130.5),(425,132),(450,133),(500,136),(550,139),(611,142),(611,127),(626,127.5),(650,134),(672,146),(690,162),(705,185)])*S+np.float32([OX,OY])
def kenar():
    m=np.zeros((H,W),np.uint8); P=np.vstack([KEN,[[KEN[-1][0],H],[KEN[0][0],H]]]); cv2.fillPoly(m,[(P*16).astype(np.int32)],255,cv2.LINE_AA,4); return 1-m.astype(np.float32)/255
RK=np.array([(112,194,226),(84,168,208),(62,128,166),(160,220,240),(44,90,122),(84,158,150)],np.float32); RP=np.cumsum([.30,.28,.16,.13,.07,.06])
r=np.random.RandomState(21); XM=(430*S+OX); SURE=7.0
def gur(t,s): q=np.random.RandomState(s).normal(0,1,900); x=(np.asarray(t)*6)%890; i=x.astype(int); a=x-i; a=a*a*(3-2*a); return q[i]*(1-a)+q[i+1]*a
def kur():
    dog=[];ox=[];oy=[];vt=[];L=[];z=[];tu=[]
    # tutamlar
    t=.0
    while t<SURE:
        t+=r.exponential(.042); n=int(r.uniform(90,300)); cx=XM+float(np.clip(78*r.normal()+22*gur(t,1),-135,125)); rr=r.uniform(14,38); zz=r.uniform(-1,1); v=r.uniform(900,1120); uz=r.uniform(1.0,2.2)
        e=r.normal(0,1,(n,2)); dog+=[t]*n; ox+=list(cx+e[:,0]*rr); oy+=list(e[:,1]*rr*uz); vt+=list(v-30*np.abs(e[:,0])+r.normal(0,16,n)); L+=list(r.uniform(18,72,n)); z+=list(zz+r.normal(0,.28,n)); tu+=[1]*n
    nT=len(dog); n=int(4300*SURE); T=np.sort(r.rand(n)*SURE); dog+=list(T); ox+=list(XM+30*gur(T,2)+(r.normal(0,1,n)*(80+16*gur(T,3))).clip(-205,175)); oy+=[0]*n; vt+=list(r.uniform(560,980,n)); L+=list(np.exp(r.normal(3.15,.5,n)).clip(8,78)); z+=list(r.normal(0,.75,n)); tu+=[0]*n
    A={k:np.array(v,np.float32) for k,v in dict(dog=dog,ox=ox,oy=oy,vt=vt,L=L,z=z,tu=tu).items()}; n=len(dog); A['th']=r.rand(n)*6.283; A['w']=r.normal(0,2.6,n)*np.where(A['tu']>0,.35,1); A['fi']=r.rand(n)*6.283; A['wf']=r.normal(0,4,n)*np.where(A['tu']>0,.3,1); A['eg']=r.normal(0,.16,n); A['g']=np.clip(np.exp(r.normal(.12,.28,n)),.7,2.2); A['c']=RK[np.searchsorted(RP,r.rand(n)).clip(0,5)]; A['par']=r.normal(1,.16,n).clip(.55,1.45); A['sal']=r.rand(n)*6.283; return A
A=kur(); nc=int(9000*SURE); CT=np.sort(r.rand(nc)*SURE); CH=dict(dog=CT,ox=XM+30*gur(CT,2)+(r.normal(0,1,nc)*105).clip(-230,190),vt=r.uniform(330,820,nc),p=r.rand(nc)*6.283,g=r.uniform(.35,1.15,nc),c=RK[np.searchsorted(RP,r.rand(nc)).clip(0,5)]*1.02)
V0=620.; BY=-90.
def dus(a,vt): T=.38; return vt*a-(vt-V0)*T*(1-np.exp(-a/T))
def akis(t,mk):
    AL=6; top=np.zeros((H,W,4),np.float32); dr=np.argsort(A['z'],kind='stable')
    for s in range(AL):
        ts=t-s/(AL-1)/230; a=ts-A['dog']; y=BY+A['oy']+dus(np.maximum(a,0),A['vt']); I=dr[(a[dr]>0)&(y[dr]<740)&(y[dr]>-120)]; a=a[I]; y=y[I]; zz=A['z'][I]; of=1+.13*zz
        x=A['ox'][I]+np.sin(A['sal'][I]+a*4.2)*np.where(A['tu'][I]>0,3,9)+22*a; x=W*.5+(x-W*.5)*of
        th=A['th'][I]+A['w'][I]*a; fi=A['fi'][I]+A['wf'][I]*a; kis=np.sqrt(1-(.86*np.sin(fi))**2); l=A['L'][I]*of*kis*.5; g=A['g'][I]*of*.47
        ux,uy=np.cos(th)*l,np.sin(th)*l; nx,ny=-np.sin(th),np.cos(th); e=A['eg'][I]*l
        isik=(.80+.26*np.abs(np.cos(th-.9))+.13*zz.clip(-1.5,1.5))*A['par'][I]; C=(A['c'][I]*isik[:,None]).clip(0,252)
        x0,y0,xm,ym,x1,y1=x-ux,y-uy,x+nx*e,y+ny*e,x+ux,y+uy
        im=np.zeros((780,W,4),np.uint8); Q=np.stack([np.stack([x0,y0],1),np.stack([xm+nx*g,ym+ny*g],1),np.stack([x1,y1],1),np.stack([xm-nx*g,ym-ny*g],1),],1); Q0=np.stack([np.stack([x0+nx*g*.7,y0+ny*g*.7],1),np.stack([xm+nx*g,ym+ny*g],1),np.stack([x1+nx*g*.6,y1+ny*g*.6],1),np.stack([x1-nx*g*.6,y1-ny*g*.6],1),np.stack([xm-nx*g,ym-ny*g],1),np.stack([x0-nx*g*.7,y0-ny*g*.7],1)],1); Q0=(Q0*16).astype(np.int32); CC=C.tolist()
        for q,c in zip(Q0,CC): cv2.fillPoly(im,[q],(c[0],c[1],c[2],255),cv2.LINE_AA,4)
        kat=im.astype(np.float32); kat[...,3]/=255
        # kepek/toz parcaciklari
        ca=ts-CH['dog']; cy=BY+dus(np.maximum(ca,0),CH['vt']); q=(ca>0)&(cy<740)&(cy>0); cx=CH['ox'][q]+np.sin(CH['p'][q]+ca[q]*5)*10+26*ca[q]; cy=cy[q]; gg=CH['g'][q]; cc=CH['c'][q]; xi,yi=np.floor(cx).astype(int),np.floor(cy).astype(int); fx,fy=cx-xi,cy-yi; ac=np.zeros((780,W,4),np.float32)
        for dx,dy,w in ((0,0,(1-fx)*(1-fy)),(1,0,fx*(1-fy)),(0,1,(1-fx)*fy),(1,1,fx*fy)):
            m=(xi+dx>=0)&(xi+dx<W); f=(yi+dy)[m]*W+(xi+dx)[m]; ww=(w*gg)[m]
            for ch in range(3): ac[...,ch]+=np.bincount(f,ww*cc[m,ch],W*780).reshape(780,W)
            ac[...,3]+=np.bincount(f,ww,W*780).reshape(780,W)
        al=1-np.exp(-ac[...,3]*1.2); ac[...,:3]*=(al/np.maximum(ac[...,3],1e-4))[...,None]; ac[...,3]=al; kat=ac*(1-kat[...,3:])+kat; top[:780]+=kat/AL
    return top
def ciz(t,bg,mk):
    q=akis(t,mk); a=q[...,3:]; M=mk[...,None]; f=bg.copy()
    b=cv2.GaussianBlur(cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),16); b=cv2.resize(b,(W,H))[...,None]*.40*M; f=f*(1-b)+np.array([150,200,226],np.float32)*b
    # agizda hafif toz bulutu
    gy=min(1,max(0,(t-.9)/1.0)); Y,X=np.mgrid[0:H:4,0:W:4].astype(np.float32); d=np.exp(-((X-XM-40)/230)**2-((Y-640)/62)**2); n=cv2.resize(cv2.GaussianBlur(np.random.RandomState(9).rand(60,200).astype(np.float32),(0,0),3)[:,int(t*9):int(t*9)+110],(W//4,H//4),interpolation=cv2.INTER_CUBIC); n=(n-.5)*5+.75; d=cv2.resize((d*n.clip(0,1.4)).astype(np.float32),(W,H))[...,None]*.34*gy*M
    f=f*(1-a*M)+q[...,:3]*M; f=f*(1-d)+np.array([168,210,230],np.float32)*d
    return f
if __name__=='__main__':
    bg=zemin(); mk=kenar(); L=[ciz(float(x),bg,mk).clip(0,255).astype(np.uint8) for x in sys.argv[1:]]; cv2.imwrite('/tmp/k.jpg',np.hstack([cv2.resize(l,(540,960),interpolation=cv2.INTER_AREA) for l in L])); cv2.imwrite('/tmp/a.png',L[-1][80:830,200:960])
