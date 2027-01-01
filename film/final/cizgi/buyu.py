# 5. sahne: torun buyur, cizgiler cekilir, Dedem cizgisini gecer, golge kasketin altina gelir
import numpy as np,cv2,json,math,sys,subprocess
from PIL import Image,ImageDraw,ImageFont
from scipy.spatial import cKDTree
from skimage.morphology import skeletonize
src=open('/home/claude/film/sb/yazan.py').read(); exec(src[src.index('def sirala'):src.index('for s,(x,y),fs in SAT')])
src=open('/home/claude/film/final/dede/golge.py').read(); exec(src[src.index('def egri('):src.index('def dol(')]); exec(src[src.index('def don('):src.index('def uzuv(')]); exec(src[src.index('def ornekle('):src.index('EL_K=')]); exec(src[src.index('TB=[('):src.index('ss=lambda')].split('def ornekle')[0])
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(1,max(0,(x-a)/(b-a))))
W,H=1080,1920; PX=12; Z0,Z1=95,205   # cm
P=lambda x,z:((x+47)*PX,(Z1-z)*PX); GW,GH=40*PX,110*PX
# ---- yazilar (pervaz x -7..7)
PM=60; CW,CH=14*PM,110*PM; px=lambda x:(x+7)*PM; pz=lambda z:(Z1-z)*PM; R=np.random.RandomState(7); fo=ImageFont.truetype('/home/claude/film/sb/cv-tam.ttf',int(3.0*PM)); fd=ImageFont.truetype('/home/claude/film/sb/cv-tam.ttf',int(3.5*PM))
ZY={3:94.5,4:101.6,5:108.7,6:115.7,7:122.8,8:129.2,9:135.2,10:141.2,11:147.0,12:152.8,13:158.9,14:165.3,'Dedem':172.2,15:179.6}
T0={8:(6,9,10,14),9:(17,20,21,25),10:(28,31,32,36),11:(38,41,42,46),12:(48,51,52,56),13:(58,61,62,66),14:(68,71,72,76),15:(91,99,102,114)}
EG={3:-.045,4:.05,5:.008,6:-.03,7:.025,8:-.02,9:.03,10:-.01,11:.035,12:-.03,13:.015,14:-.02,'Dedem':.0,15:.03}
M=np.zeros((CH,CW),np.float32); T=np.full((CH,CW),9999.,np.float32); YOL=[]
def ekle(m,yol,t0,t1):
    st=np.r_[0,np.hypot(*np.diff(yol,axis=0).T)]; st=np.where(st>8,st*.4+10,st); z=np.cumsum(st); z=z/z[-1]; t=t0+(t1-t0)*z; y,x=np.where(m>.02); d,i=cKDTree(yol).query(np.c_[x,y]); v=m[y,x]; g=v>M[y,x]; M[y[g],x[g]]=v[g]; T[y[g],x[g]]=t[i[g]]
    if t0>=0: YOL.append((t,yol))
for yas,z in ZY.items():
    a,b,c,d=T0.get(yas,(-20,-19,-19,-18)); n=500; xa,xb=-4.8+R.uniform(-.2,.2),4.3+R.uniform(-.2,.2); xs=np.linspace(xa,xb,n); w=np.cumsum(R.randn(n))*.0022; w-=np.linspace(w[0],w[-1],n); w+=.04*np.sin(xs*1.4+len(str(yas))); zs=z+EG[yas]*(xs-xa-4.5)+w; L=np.c_[px(xs),pz(zs)]; m=np.zeros((CH,CW),np.uint8); k=6 if yas=='Dedem' else 4
    for i in range(n-1): cv2.line(m,(int(L[i,0]*16),int(L[i,1]*16)),(int(L[i+1,0]*16),int(L[i+1,1]*16)),255,int(k+1.6*math.sin(i*.02+z)+R.randint(0,2)),cv2.LINE_AA,4)
    ekle(m.astype(np.float32)/255,L,a,b); s='Dedem' if yas=='Dedem' else f'{yas} yaş'; f_=fd if yas=='Dedem' else fo; x=px(-3.0 if yas=='Dedem' else -2.4); y=pz(z)-(3.95 if yas=='Dedem' else 3.35)*PM; ys=[]; m=np.zeros((CH,CW),np.float32)
    for i,ch in enumerate(s):
        if ch==' ': continue
        im=Image.new('L',(CW,CH)); ImageDraw.Draw(im).text((x+f_.getlength(s[:i+1])-f_.getlength(ch),y),ch,font=f_,fill=255); q=np.asarray(im); y0=max(0,int(y)-40); sk=skeletonize(q[y0:y0+420]>128); o=sirala(sk); o[:,1]+=y0; ys.append(o); m=np.maximum(m,q.astype(np.float32)/255)
    if yas=='Dedem': m=cv2.dilate(m,np.ones((3,3)))
    ekle(m,np.concatenate(ys),c,d)
g=cv2.GaussianBlur(R.rand(CH,CW).astype(np.float32),(0,0),sigmaX=.8,sigmaY=1.7); g=(g-g.mean())/g.std(); INK=cv2.GaussianBlur(M,(0,0),1.0)*np.clip(.84+.15*g,.35,1); YOL.sort(key=lambda q:q[0][0])
def kalem_yer(f):
    for t,Q in YOL:
        if t[0]<=f<=t[-1]: i=int(np.searchsorted(t,f).clip(0,len(t)-1)); return Q[i,0]/PM-7,Z1-Q[i,1]/PM,0.,1.
    on=[q for q in YOL if q[0][-1]<f]; ar=[q for q in YOL if q[0][0]>f]
    if not on: B=ar[0][1][0]; k=(ar[0][0][0]-f)/6; return B[0]/PM-7+3*k,Z1-B[1]/PM+2*k,1.5*k,max(0,1-k*.2)
    if not ar: A=on[-1][1][-1]; k=(f-on[-1][0][-1])/12; return A[0]/PM-7+9*k*k,Z1-A[1]/PM+5*k*k,3*k,max(0,1-max(0,k-.6)*2.5)
    A,ta=on[-1][1][-1],on[-1][0][-1]; B,tb=ar[0][1][0],ar[0][0][0]; u=(f-ta)/(tb-ta); v=u*u*(3-2*u); return (A[0]+(B[0]-A[0])*v)/PM-7,Z1-(A[1]+(B[1]-A[1])*v)/PM,1.2*math.sin(math.pi*u),1.
# ---- torun: cocuk -> delikanli
TT=[(-25.6,150),(-26.0,154.6),(-27.4,156.6),(-30.6,157.2),(-32.4,158.6),(-32.7,160.6),(-32.0,162.0),(-32.9,163.2),(-32.5,164.2),(-33.3,165.4),(-32.7,167.0),(-34.7,168.3),(-34.1,170.4),(-32.8,173.0),(-32.9,175.6),(-32.0,179.0),(-28.4,182.0),(-21.5,183.2),(-15.0,181.0),(-12.2,175.6),(-12.4,169.6),(-14.0,164.4),(-14.6,159),(-14.2,154),(-13.4,150)]
TGV=[(-25.2,153),(-27.4,149.6),(-32.6,145.6),(-36.2,138.6),(-37.2,129),(-36.2,117),(-34.6,105),(-34.2,90),(-10.4,90),(-10.2,105),(-9.8,120),(-9.9,132),(-10.8,141.5),(-12.4,148.6),(-13.4,153)]
KTB,KSC,KTG=(ornekle(egri(q)) for q in (TB,SAC,TG)); TTB=ornekle(egri(TT)); TSC=ornekle(egri([(-32.6,176.0),(-33.0,179.4),(-31.0,182.2),(-28.6,183.6),(-25.4,184.4),(-21.4,184.7),(-17.6,184),(-13.8,181.4),(-11.6,176.6),(-11.4,170.6),(-13.0,165.6),(-15.0,167.0),(-17.6,172.6),(-24.4,176.4),(-30.0,175.6)])); TTG=ornekle(egri(TGV,(7,8)))
ust=lambda Q:Q[:,1].max()
KT=[(-10,124.5),(6,128.4),(17,134.4),(28,140.4),(38,146.2),(48,152),(58,158.1),(68,164.5),(80,171.4),(90,178.6),(97,180.4),(200,180.4)]
def boy(f): return np.interp(f,[a for a,_ in KT],[b for _,b in KT])*.55+.45*np.mean([np.interp(f+d,[a for a,_ in KT],[b for _,b in KT]) for d in (-5,-2.5,0,2.5,5)])
def golge(f):
    b=boy(f); g=min(1,max(0,(b-124)/(180.4-124))); gy=ss(.15,.85,g); t=f/30; m=np.zeros((GH,GW),np.uint8); D=b-124; DT=b-180.4-3.0
    def kar(K,V): A=K+np.array([0,D]); B=V+np.array([0,DT]); return A*(1-gy)+B*gy
    bas=-9*(1-ss(100,122,f))*(1-ss(0,20,f)*.6)+3.0*ss(112,134,f)+1.0*math.sin(t*1.3); tg=kar(KTG,TTG); alt=tg[:,1]<b-42; tg[alt,1]-=60*(1-gy*.2)*0; c=np.array([-19.5+.5*gy,b-24+1.5*gy]); tg[:,0]-=.25*math.sin(t*1.9)*np.clip((tg[:,1]-(b-60))/30,0,1)
    poly=lambda Q:cv2.fillPoly(m,[np.int32([[v*16 for v in P(*q)] for q in Q])],255,cv2.LINE_AA,4)
    y=tg[:,1].min(); poly(tg); poly([(-30*(1-gy)-34.2*gy+2*(1-gy),y+2),(-11,y+2),(-11,80),(-30,80)]); poly(don(kar(KTB,TTB),c,bas)); poly(don(kar(KSC,TSC),c,bas))
    k=cv2.GaussianBlur(m,(0,0),1.7*PX).astype(np.float32); k=np.clip((k-122)*8,0,255); zs=Z1-np.arange(GH)/PX; ag=np.clip((b-23.5-zs)/3,0,1)[:,None]; return (m*(1-ag)+k*ag).clip(0,255).astype(np.uint8)
# ---- birlestirme
Hj=json.load(open('h.json'))
def hazir(ek):
    A,B=(cv2.imread(f'{n}{ek}.png').astype(np.float32) for n in 'AB'); K=cv2.imread(f'M{ek}.png',-1)[...,3].astype(np.float32)/255; h,w=A.shape[:2]; q=lambda a:np.float32([(x*w,y*h) for x,y in Hj[a]])
    Hd=cv2.getPerspectiveTransform(np.float32([P(-47,95),P(-7,95),P(-7,205),P(-47,205)]),q('duvar')); Hp=cv2.getPerspectiveTransform(np.float32([(0,CH),(CW,CH),(CW,0),(0,0)]),q('perv')); pm=np.zeros((h,w),np.float32); cv2.fillPoly(pm,[np.int32(q('perv'))],1.,cv2.LINE_AA)
    # pervaz dibindeki koyu serit golgede leke yapmasin
    xe=int(q('duvar')[1][0])+2; xs=int(xe-.20*w); ref=cv2.GaussianBlur(B[:,xs-int(.06*w):xs].mean(1,keepdims=True).reshape(h,1,3),(0,0),sigmaX=.1,sigmaY=10).reshape(h,1,3); tex=np.clip(B/np.maximum(cv2.GaussianBlur(B,(0,0),9*w/1440),4),.7,1.35); gr=np.clip((np.arange(w)-xs+.05*w)/(.10*w),0,1)[None,:,None]*(np.arange(w)<=xe)[None,:,None]; B2=B*(1-gr)+ref*tex*gr; 
    return dict(A=A,B=B,B2=B2.astype(np.float32),K=K[...,None],Hd=Hd,Hp=Hp,pm=pm[...,None],w=w,h=h)
KLM=cv2.imread('kalem.png',-1).astype(np.float32); KLM[...,:3]*=KLM[...,3:]/255; KU=[float(v) for v in open('kalem.txt').read().split()]; KU=(KU[0]*KLM.shape[1],KU[1]*KLM.shape[0])
def gun(f):
    """yil gecisleri: yumusak kararma"""
    s=1.
    for c,w in ((13,7),(33,7),(54,7),(76,7)): s=min(s,1-.62*math.exp(-((f-c)/w*1.5)**2))
    return s
def ciz(f,V):
    A,B,B2,K,pm,w,h=(V[k] for k in ('A','B','B2','K','pm','w','h')); o=w/1440; t=f/30; gs=gun(f)
    s=cv2.GaussianBlur(cv2.warpPerspective(golge(f),V['Hd'],(w,h),flags=cv2.INTER_LINEAR),(0,0),6.5*o)[...,None].astype(np.float32)/255*(1-pm)*(1-K)*.99*ss(-2,10,f)
    # kalem ve golgesi
    pr=lambda x,z:(lambda q:(q[0]/q[2],q[1]/q[2]))(V['Hp']@np.array([px(x),pz(z),1.])); yer=[kalem_yer(f+d) for d in np.linspace(-.28,.28,9)]; x,z,kalk,gr=yer[4]; sp=np.zeros((h,w),np.float32); tip=pr(x+.65*kalk,z-.55*kalk); cm=abs(pr(1,150)[0]-pr(0,150)[0]); kl=.37*cm
    cv2.fillPoly(sp,[np.int32([(tip[0]*8,tip[1]*8),((tip[0]+1.8*cm)*8,(tip[1]-kl)*8),((tip[0]+15*cm)*8,(tip[1]-kl+.9*cm)*8),((tip[0]+15*cm)*8,(tip[1]+kl+.9*cm)*8),((tip[0]+1.8*cm)*8,(tip[1]+kl)*8)])],1.,cv2.LINE_AA,3); sp=cv2.GaussianBlur(sp,(0,0),(1.5+kalk*1.5)*o)[...,None]*.9*gr
    a=A-B; f_=(B*(1-s)+B2*s)*(.62+.38*gs)+a*(1-s)*(1-sp)*gs*np.array([.80+.20*gs,.92+.08*gs,1.0],np.float32); f_=f_.astype(np.float32); f_*=1+.07*ss(104,140,f)
    ink=INK*np.clip((f-T)/.6,0,1).astype(np.float32); kc=max(.1,abs(pr(1,150)[0]-pr(0,150)[0])/PM); ikk=cv2.resize(ink,None,fx=kc,fy=kc,interpolation=cv2.INTER_AREA); ik=cv2.warpPerspective(ikk,V['Hp']@np.diag([ink.shape[1]/ikk.shape[1],ink.shape[0]/ikk.shape[0],1.]),(w,h),flags=cv2.INTER_LINEAR)[...,None]; f_=f_*(1-ik*np.array([.84,.87,.89],np.float32)*pm)
    if gr>0:
        kk=np.zeros((h,w,4),np.float32); sc=w/KLM.shape[1]
        for xx,zz,kx,_ in yer: q=pr(xx-.0*kx,zz+.0); kk+=cv2.warpAffine(KLM,np.float32([[sc,0,q[0]-KU[0]*sc],[0,sc,q[1]-KU[1]*sc]]),(w,h),flags=cv2.INTER_AREA)/9
        al=kk[...,3:]/255*gr; f_=f_*(1-al)+kk[...,:3]*gr*(.45+.55*gs)
    # anahtar pariltisi
    pa=math.exp(-((f-124)/6)**2)
    if pa>.03: kx,ky=.632*w,.470*h; Y_,X_=np.mgrid[0:h,0:w].astype(np.float32); d=np.hypot(X_-kx,Y_-ky)/o; isk=(np.exp(-(d/16)**2)*210+np.exp(-np.abs(X_-kx)/o/46-((Y_-ky)/o/2.2)**2)*120+np.exp(-np.abs(Y_-ky)/o/46-((X_-kx)/o/2.2)**2)*120)*pa; f_=f_+isk[...,None]*np.array([.62,.88,1.0],np.float32)
    # toz
    Rt=np.random.RandomState(8); tz=np.zeros((h//2,w//2),np.float32)
    for i in range(60):
        x0,y0,r_,al_,vx,vy,fz=Rt.rand(),Rt.rand(),Rt.uniform(1,4),Rt.uniform(.25,.9),Rt.uniform(-.006,.012),Rt.uniform(-.01,.006),Rt.rand()*6.28; cv2.circle(tz,(int((x0*.95+vx*t+.006*math.sin(t*.8+fz))*w/2*16),int((y0+vy*t)*h/2*16)),int(r_*o*16),float(al_*(.6+.4*math.sin(t*2+fz))),-1,cv2.LINE_AA,4)
    f_=f_+cv2.resize(cv2.GaussianBlur(tz,(0,0),1.1*o+.3),(w,h))[...,None]*(1-s*.7)*gs*np.array([60,85,105],np.float32)*.7
    zb=boy(f); q=ss(0,96,f); cz=zb-13+4*(1-q)-4*ss(96,140,f); cy=pr(0,cz)[1]/h; z_=1.40-.13*ss(20,92,f)+.055*ss(104,150,f); cx=.523-.021*q; ww=w/z_; hh=ww*16/9; x0=min(max(cx*w-ww/2,0),w-ww); y0=min(max(cy*h-hh/2,0),h-hh); k=W/ww
    return cv2.warpAffine(f_.clip(0,255).astype(np.float32),np.float32([[k,0,-x0*k],[0,k,-y0*k]]),(W,H),flags=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='deneme': V=hazir(sys.argv[2] if sys.argv[2]!='-' else ''); cv2.imwrite('/tmp/g.jpg',np.hstack([cv2.resize(ciz(float(x),V),(378,672),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]]))
    else:
        a,b,c=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; V=hazir(''); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','10','-preset','veryfast','-pix_fmt','yuv444p',c],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(ciz(n,V).tobytes())
        p.stdin.close(); print(p.wait())
