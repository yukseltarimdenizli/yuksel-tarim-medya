# 108-113 sn: torun buyumus, kasket basinda; kendi cocuguna "3 yas" cizgisi ceker (genis + yakin)
import sys,os,cv2,numpy as np,json,math,subprocess
KD='/home/claude/film/final/'; sys.path[:0]=[KD+'dede',KD+'cizgi']
os.chdir(KD+'cizgi'); import buyu as by
os.chdir(KD+'dede'); import golge as gl
os.chdir(KD+'yeni'); W,H=1080,1920; ss=by.ss; PX=gl.PX; KES=70
don,egri,dol,uzuv,ik=gl.don,gl.egri,gl.dol,gl.uzuv,gl.ik
BAS=list(gl.BAS); i=BAS.index((-47.4,148.6)); BAS[i-1:i+3]=[(-48.9,147.2),(-48.6,148.8),(-49.0,150.2),(-48.6,151.4)]
kuc=lambda Q,sx,sz,ox=-12.6: [(ox+(x-ox)*sx,z*sz) for x,z in Q]
def golge(t):
    m=np.zeros((gl.GH,gl.GW),np.uint8); nf=math.sin(t*1.7); HIP=(-70,74); EGIL=-10.5-1.0*ss(0,2,t); lean=lambda Q:don(Q,HIP,EGIL)
    dol(m,egri(gl.BAC,(0,1,8,9,19,20))); g=np.array(gl.GOV,float); g[:,0]-=nf*.25*np.clip((g[:,1]-70)/50,0,1); g2=lean(g); w=np.clip((g[:,1]-74)/16,0,1)[:,None]; dol(m,egri(g*(1-w)+g2*w,(8,9)))
    c=(-64,142); bd=-9+1.0*math.sin(t*1.1); up=np.array([3.4,2.6]); B_=np.array(BAS,float); B_[1:-1]+=up; K_=np.array(gl.KAS,float)+up; dol(m,egri(lean(don(B_,c,bd)))); dol(m,egri(lean(don(K_,c,bd)),(0,14)))
    # cizen kol: kalem ucu cizgi boyunca gider
    x=-15.4+2.2*ss(.9,2.1,t)+.25*math.sin(t*9)*ss(.8,1.0,t); z=102.2+.25*math.sin(t*3.1)+5*(1-ss(0,.8,t)); el=np.array([x,z]); ea=math.radians(-14); R2=np.array([[math.cos(ea),math.sin(ea)],[-math.sin(ea),math.cos(ea)]]); bl=el+np.array([-7.3,.1])@R2
    S=lean([(-69.5,123.5)])[0]; D=ik(S,bl,27.5,25.5,-1); kol=np.zeros_like(m); uzuv(kol,S,D,6.6,4.9,.3); uzuv(kol,D,bl,4.9,3.3,.35); m=np.maximum(m,gl.yumusat(kol,.9)); d=(bl-D)/np.hypot(*(bl-D)); uzuv(m,bl-d*2.6,bl-d*.5,3.55,3.5)
    k0=el+np.array([-5.2,5.4])@R2; k1=np.array([x+8.6,z-3.7]); uzuv(m,k0,k1+(k0-k1)*.10,.55,.55); uzuv(m,k1+(k0-k1)*.10,k1,.5,.1); dol(m,gl.EL_K@R2+el)
    # kucuk cocuk (3 yas): basi govdesine gore buyuk
    dol(m,egri(kuc(gl.TBC,.86,.715),(0,1,8,9))); dol(m,egri(kuc(gl.TG,.86,.715),(6,7))); cb=(-19.5,100); tb=2.5*math.sin(t*2.1)-4*ss(.2,.8,t); yr=lambda Q:(don(Q,cb,tb)-np.array(cb))*.90+np.array([-18.4,71.6]); dol(m,egri(yr(gl.TB))); dol(m,egri(yr(gl.SAC)))
    return m
# ---- genis plan
os.chdir(KD+'dede'); VD=gl.hazir(''); os.chdir(KD+'yeni')
def genis(t):
    A,B,Hd,Hp,pm,w,h=VD; o=w/1620; g=golge(t).astype(np.float32)/255; gk=cv2.copyMakeBorder(g,0,0,0,16*PX,cv2.BORDER_CONSTANT); at=lambda M,s,b:cv2.GaussianBlur(cv2.warpPerspective(s,M,(w,h),flags=cv2.INTER_LINEAR),(0,0),b*o); s=at(Hd,g,5.5)[...,None]*(1-pm)+at(Hp,gk,5.0)[...,None]*pm; yy=np.arange(h)[:,None,None]/h; s=s*np.clip((.925-yy)/.02,0,1); f=B+(A-B)*(1-s*.90)*1.06
    # kapidaki butun yillar
    q=np.float32([(x*w,y*h) for x,y in gl.H_['perv']]); M0=cv2.getPerspectiveTransform(np.float32([(0,215*by.PM),(by.CW,215*by.PM),(by.CW,0),(0,0)]),q); M1=M0@np.float64([[1,0,0],[0,1,(215-by.Z1)*by.PM],[0,0,1]]); kc=.16; ik_=cv2.resize(by.INK,None,fx=kc,fy=kc,interpolation=cv2.INTER_AREA); ik_=cv2.warpPerspective(ik_,M1@np.diag([1/kc,1/kc,1.]),(w,h),flags=cv2.INTER_LINEAR)[...,None]; f=f*(1-np.clip(ik_*1.15,0,1)*np.array([.80,.84,.87]))
    Rt=np.random.RandomState(18); tz=np.zeros((h//2,w//2),np.float32)
    for i in range(70):
        x0_,y0_,r_,al_,vx,vy,fz=Rt.rand(),Rt.rand(),Rt.uniform(1,4.2),Rt.uniform(.25,.9),Rt.uniform(-.006,.012),Rt.uniform(-.01,.006),Rt.rand()*6.28; cv2.circle(tz,(int((x0_*.72+vx*t+.006*math.sin(t*.8+fz))*w/2*16),int((.12+y0_*.8+vy*t)*h/2*16)),int(r_*o*16),float(al_*(.6+.4*math.sin(t*2+fz))),-1,cv2.LINE_AA,4)
    f=f+cv2.resize(cv2.GaussianBlur(tz,(0,0),1.4),(w,h))[...,None]*(1-s*.7)*np.array([70,95,115],np.float32)*.6
    u=t/2.35; z=1.50+.14*ss(0,1.2,u)+.03*u; cx=.392+.03*ss(0,1,u); cy=.475+.03*ss(0,1,u); ww=w/z; hh=ww*16/9; x0=min(max(cx*w-ww/2,0),w-ww); y0=min(max(cy*h-hh/2,0),h-hh); k=W/ww
    return cv2.warpAffine(f.clip(0,255).astype(np.float32),np.float32([[k,0,-x0*k],[0,k,-y0*k]]),(W,H),flags=cv2.INTER_CUBIC).clip(0,255)
# ---- yakin plan: eski cizgiler + yeni "3 yas"
from PIL import Image,ImageDraw,ImageFont
from skimage.morphology import skeletonize
from scipy.spatial import cKDTree
PM=90; Z1=125; Z0=70; CW,CH=14*PM,(Z1-Z0)*PM; px=lambda x:(x+7)*PM; pz=lambda z:(Z1-z)*PM; R=np.random.RandomState(7)
def isaret(s,z,eg,kal,fs,t0=None):
    f_=ImageFont.truetype('/home/claude/film/sb/cv-tam.ttf',int(fs*PM)); n=500; xs=np.linspace(-4.8,4.3,n); w=np.cumsum(R.randn(n))*.0022; w-=np.linspace(w[0],w[-1],n); L=np.c_[px(xs),pz(z+eg*(xs+.3)+w)]; m=np.zeros((CH,CW),np.uint8)
    for i in range(n-1): cv2.line(m,(int(L[i,0]*16),int(L[i,1]*16)),(int(L[i+1,0]*16),int(L[i+1,1]*16)),255,int(kal+2*math.sin(i*.02+z)+R.randint(0,2)),cv2.LINE_AA,4)
    x=px(-2.4); y=pz(z)-3.35*PM*fs/3.0; ys=[]; m2=np.zeros((CH,CW),np.float32)
    for i,ch in enumerate(s):
        if ch==' ': continue
        im=Image.new('L',(CW,CH)); ImageDraw.Draw(im).text((x+f_.getlength(s[:i+1])-f_.getlength(ch),y),ch,font=f_,fill=255); q=np.asarray(im).astype(np.float32)/255; m2=np.maximum(m2,q)
        if t0: yy0=max(0,int(y)-60); o=by.sirala(skeletonize(np.asarray(im)[yy0:yy0+620]>128)); o[:,1]+=yy0; ys.append(o)
    return m.astype(np.float32)/255,L,m2,ys
ESKI=np.zeros((CH,CW),np.float32)
for s,z,e in (('3 yaş',94.5,-.045),('4 yaş',101.6,.05),('5 yaş',108.7,.008),('6 yaş',115.7,-.03)): a,_,b,_=isaret(s,z,e,6,3.0); ESKI=np.maximum(ESKI,np.maximum(a,b))
g=cv2.GaussianBlur(R.rand(CH,CW).astype(np.float32),(0,0),sigmaX=1.2,sigmaY=2.6); g=(g-g.mean())/g.std(); ESKI=cv2.GaussianBlur(ESKI,(0,0),1.5)*np.clip(.50+.16*g,.15,.8)
ya,YL,yb,YY=isaret('3 yaş',88.0,.02,10,3.3,True); yb=cv2.dilate(yb,np.ones((3,3)))
YENI=np.zeros((CH,CW),np.float32); TT=np.full((CH,CW),9999.,np.float32); YOL=[]
def ekle(m,yol,t0,t1):
    st=np.r_[0,np.hypot(*np.diff(yol,axis=0).T)]; st=np.where(st>8,st*.4+14,st); z=np.cumsum(st); z=z/z[-1]; t=t0+(t1-t0)*z; y,x=np.where(m>.02); d,i=cKDTree(yol).query(np.c_[x,y]); v=m[y,x]; g=v>YENI[y,x]; YENI[y[g],x[g]]=v[g]; TT[y[g],x[g]]=t[i[g]]; YOL.append((t,yol))
ekle(ya,YL,5,22); ekle(yb,np.concatenate(YY),28,64); YINK=cv2.GaussianBlur(YENI,(0,0),1.4)*np.clip(.90+.12*g,.5,1)
def kyer(f):
    for t,Q in YOL:
        if t[0]<=f<=t[-1]: i=int(np.searchsorted(t,f).clip(0,len(t)-1)); return Q[i,0]/PM-7,Z1-Q[i,1]/PM,0.
    if f<YOL[0][0][0]: B=YOL[0][1][0]; k=(YOL[0][0][0]-f)/5; return B[0]/PM-7+1.5*k,Z1-B[1]/PM+1.6*k,1.2*k
    if f>YOL[1][0][-1]: A=YOL[1][1][-1]; k=(f-YOL[1][0][-1])/9; return A[0]/PM-7+3.5*k*k,Z1-A[1]/PM+2.6*k*k,1.6*k
    A,B=YOL[0][1][-1],YOL[1][1][0]; u=(f-YOL[0][0][-1])/(YOL[1][0][0]-YOL[0][0][-1]); v=u*u*(3-2*u); return (A[0]+(B[0]-A[0])*v)/PM-7,Z1-(A[1]+(B[1]-A[1])*v)/PM,1.0*math.sin(math.pi*u)
VY={}
def yakin(f,ek=''):
    if not VY:
        A=cv2.imread(f'A{ek}.png').astype(np.float32); B=cv2.imread(f'B{ek}.png'); B=A*.45 if B is None else B.astype(np.float32); K=cv2.imread('kalem.png',-1).astype(np.float32); K=K/257 if K.max()>256 else K; K[...,:3]*=K[...,3:]/255; VY.update(A=A,B=B,K=K,u=[float(v) for v in open('kalem.txt').read().split()],h=json.load(open('h.json')))
    A,B,K=VY['A'],VY['B'],VY['K']; h,w=A.shape[:2]; o=w/1296; q=np.float32([(x*w,y*h) for x,y in VY['h']['perv']]); Hp=cv2.getPerspectiveTransform(np.float32([(0,pz(70)),(CW,pz(70)),(CW,pz(125)),(0,pz(125))]),q); pr=lambda x,z:(lambda v:(v[0]/v[2],v[1]/v[2]))(Hp@np.array([px(x),pz(z),1.])); cm=abs(pr(1,90)[0]-pr(0,90)[0]); t=f/30
    ink=np.maximum(ESKI,YINK*np.clip((f-TT)/.6,0,1)).astype(np.float32); kc=min(1,max(.1,cm/PM)); ii=cv2.resize(ink,None,fx=kc,fy=kc,interpolation=cv2.INTER_AREA); ii=cv2.warpPerspective(ii,Hp@np.diag([CW/ii.shape[1],CH/ii.shape[0],1.]),(w,h),flags=cv2.INTER_LINEAR)[...,None]
    yer=[kyer(f+d) for d in np.linspace(-.28,.28,7)]; x,z,kl=yer[3]; tip=pr(x+.65*kl,z-.55*kl); sp=np.zeros((h,w),np.float32); r=.36*cm; cv2.fillPoly(sp,[np.int32([(tip[0]*8,tip[1]*8),((tip[0]+1.8*cm)*8,(tip[1]-r+.1*cm)*8),((tip[0]+16*cm)*8,(tip[1]-r+1.9*cm)*8),((tip[0]+16*cm)*8,(tip[1]+r+1.9*cm)*8),((tip[0]+1.8*cm)*8,(tip[1]+r+.1*cm)*8)])],1.,cv2.LINE_AA,3); sp=cv2.GaussianBlur(sp,(0,0),(2.5+kl*3)*o)[...,None]*.85
    # yaprak golgesi gibi hafif kimildayan gunes
    F=B+(A-B)*(1-sp)*(1+.03*math.sin(t*1.7)); F=F*(1-ii*np.array([.82,.86,.88]))
    sc=w/K.shape[1]; kk=np.zeros((h,w,4),np.float32)
    for xx,zz,_ in yer: p=pr(xx,zz); kk+=cv2.warpAffine(K,np.float32([[sc,0,p[0]-VY['u'][0]*w],[0,sc,p[1]-VY['u'][1]*h]]),(w,h),flags=cv2.INTER_LINEAR)/7
    F=F*(1-kk[...,3:]/255)+kk[...,:3]; u=f/80; zz=1.16+.10*u; cx,cy=.47,.565+.01*u; ww=w/zz; hh=ww*16/9; x0=min(max(cx*w-ww/2,0),w-ww); y0=min(max(cy*h-hh/2,0),h-hh); k=W/ww
    return cv2.warpAffine(F.clip(0,255).astype(np.float32),np.float32([[k,0,-x0*k],[0,k,-y0*k]]),(W,H),flags=cv2.INTER_CUBIC).clip(0,255)
def kare(n,ek=''):
    f=genis(n/30) if n<KES else yakin(n-KES,ek)
    if KES-4<=n<KES+4: pass
    return f.astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='deneme': L=[kare(int(x),sys.argv[2] if sys.argv[2]!='-' else '') for x in sys.argv[3:]]; cv2.imwrite('/tmp/k.jpg',np.hstack([cv2.resize(l,(486,864),interpolation=cv2.INTER_AREA) for l in L]))
    else:
        a,b,c=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','10','-preset','veryfast','-pix_fmt','yuv444p',c+'.tmp.mkv'],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(kare(n).tobytes())
        p.stdin.close(); r=p.wait(); os.replace(c+'.tmp.mkv',c) if r==0 else 0; print(c,r)
