# dede + torun golgesi (duvar duzleminde, cm) ve sahne birlestirme. golge.py kare.. -> deneme
import numpy as np,cv2,json,math,sys
from scipy.interpolate import splprep,splev
PX=6; GW,GH=103*PX,250*PX   # duvar -110..-7 cm, z 0..250
def P(x,z): return ((x+110)*PX,(250-z)*PX)
def egri(pts,keskin=()):
    """kapali yumusak egri (Catmull-Rom); keskin: koseleri koru"""
    p=np.array(pts,float); n=len(p); o=[]
    for i in range(n):
        a,b,c,d=p[i-1],p[i],p[(i+1)%n],p[(i+2)%n]; m1=(c-a)/2*(0 if i in keskin else 1); m2=(d-b)/2*(0 if (i+1)%n in keskin else 1); t=np.linspace(0,1,14,endpoint=False)[:,None]
        o.append((2*t**3-3*t**2+1)*b+(t**3-2*t**2+t)*m1+(-2*t**3+3*t**2)*c+(t**3-t**2)*m2)
    return np.concatenate(o)
def dol(m,pts): cv2.fillPoly(m,[np.int32([[v*16 for v in P(*q)] for q in pts])],255,cv2.LINE_AA,4)
def don(pts,c,a): a=math.radians(a); p=np.array(pts,float)-c; return p@np.array([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]])+c
def uzuv(m,A,B,ra,rb,orta=None):
    """incelen kol parcasi"""
    A,B=np.array(A,float),np.array(B,float); d=B-A; L=np.hypot(*d); d/=L; n=np.array([-d[1],d[0]]); t=np.linspace(0,1,24); r=ra+(rb-ra)*t+(orta or 0)*np.sin(np.pi*t); c=A+d*(t[:,None]*L); dol(m,np.r_[c+n*r[:,None],(c-n*r[:,None])[::-1]])
    for q,rr in ((A,ra),(B,rb)): cv2.circle(m,tuple(int(v*16) for v in P(*q)),int(rr*PX*16),255,-1,cv2.LINE_AA,4)
def ik(S,H,a,b,yon):
    S,H=np.array(S,float),np.array(H,float); d=np.hypot(*(H-S)); d=min(d,a+b-.2); u=(H-S)/max(1e-6,np.hypot(*(H-S))); c=(a*a-b*b+d*d)/(2*d); h=math.sqrt(max(0,a*a-c*c)); return S+u*c+yon*h*np.array([-u[1],u[0]])
# --- dede (saga bakar)
GOV=[(-69,137),(-77,135.5),(-83.5,130),(-87.5,121),(-89.5,110),(-89,98),(-88,86),(-88.5,74),(-87.5,70),(-54,70),(-52.5,74),(-50.5,86),(-49.2,98),(-49.8,109),(-51.5,119),(-54,127),(-57,133),(-60,137.5)]
BAC=[(-86,74),(-55,74),(-54,52),(-53.5,30),(-53,9),(-49,7),(-44,5),(-41.5,2.4),(-42,0),(-62,0),(-63.5,4),(-64,12),(-66,34),(-67.5,50),(-69.5,34),(-71,12),(-68,7),(-64,4.8),(-62.5,2.4),(-63,0),(-83,0),(-84.5,4),(-84.5,14),(-86,40)]
BAS=[(-58,133),(-57.4,138.6),(-55.2,140.4),(-52.4,140.2),(-50.2,141.3),(-49.5,143.4),(-50.0,145.3),(-49.3,146.3),(-48.1,147.0),(-47.4,148.6),(-47.7,150.4),(-48.2,151.5),(-46.4,152.2),(-45.3,153.5),(-46.2,155.5),(-47.9,158.0),(-48.9,160.0),(-48.3,161.8),(-49,165),(-54,168),(-64,168.4),(-72,165.5),(-74.8,160),(-75,154),(-74.2,148),(-74.4,143),(-76,138),(-78,133)]
KAS=[(-42.0,162.2),(-44.6,163.9),(-46.2,165.6),(-47.0,168.0),(-51.5,170.9),(-60.5,172.6),(-67.5,172.6),(-73.5,170.4),(-77.2,166.6),(-77,163.2),(-74.6,161.4),(-66,162.4),(-56,163),(-48.5,162.7),(-44.6,161.7)]
# --- torun (dedeye bakar, sirti pervaza)
TB=[(-23.5,98),(-25.2,101.6),(-27.6,102.3),(-28.7,104),(-28.3,105.4),(-29.2,106.4),(-28.9,107.6),(-30.9,108.8),(-30.3,110.4),(-29.2,112),(-29.3,114.6),(-28.2,118),(-25.6,120.8),(-22.2,122.2),(-18.6,122),(-15,120),(-12.9,116.4),(-12.6,112),(-13.8,107.6),(-15.6,104),(-16.3,98)]
SAC=[(-29.3,114),(-30.3,117.2),(-28.6,120),(-27,121.6),(-24.6,122.9),(-21,123.4),(-18,123.3),(-14.6,121.6),(-12.3,118),(-11.7,113),(-13,108),(-15,109),(-17,114),(-23,117),(-27.6,116)]
TG=[(-22.5,100),(-25.8,97.4),(-27.4,92),(-28.2,84),(-27.8,74),(-27.6,64),(-27.6,58),(-12.4,58),(-11.8,66),(-11.8,78),(-11.9,90),(-13,96.4),(-16.2,99.6)]
TBC=[(-27.4,62),(-12.6,62),(-12.8,48),(-13.6,42),(-14,28),(-13.4,12),(-12.2,7),(-12,2),(-12.6,0),(-27.8,0),(-29.2,1.6),(-28.4,4.4),(-24.4,6.4),(-21.8,9),(-21.6,22),(-21.4,36),(-22.6,42),(-23.4,36),(-24.8,22),(-25,10),(-26.6,8),(-27.6,44)]
def ornekle(p,n=240):
    p=np.r_[p,p[:1]]; d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; q=np.linspace(0,d[-1],n,endpoint=False); return np.c_[np.interp(q,d,p[:,0]),np.interp(q,d,p[:,1])]
EL_K=ornekle(egri([(-7.5,1.7),(-4,2.5),(-1,3.1),(2.2,2.7),(5.2,1.2),(6.6,-.3),(5.9,-1.1),(3.9,-.7),(3.4,-1.9),(1.6,-3.0),(-.8,-3.0),(-3,-2.1),(-7.5,-1.6)]))
EL_O=ornekle(egri([(-7.5,1.8),(-4,2.6),(0,2.9),(4,2.2),(7.4,.5),(9.6,-1.6),(9.7,-2.7),(8.6,-2.6),(5.6,-1.0),(2,-.5),(-1,-.9),(-2.6,-2.6),(-4.2,-3.6),(-4.9,-2.8),(-4.6,-1.5),(-7.5,-1.6)]))
def yumusat(m,cm):
    k=cv2.GaussianBlur(m,(0,0),cm*PX); return np.clip((k.astype(np.float32)-118)*9,0,255).astype(np.uint8)
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(1,max(0,(x-a)/(b-a))))
def golge(t):
    """t: sahne saniyesi; 0-2.3 isaretler, 2.3-3.6 el basa iner, sonra oksar"""
    m=np.zeros((GH,GW),np.uint8); nf=math.sin(t*1.7); od=ss(2.1,3.1,t); ok=math.sin((t-3.1)*4.2)*ss(3.1,3.5,t)*(1-ss(5.2,5.9,t))
    bd=-4-3*od+1.0*math.sin(t*1.1); tb=-ss(1.0,1.9,t)*9+ok*2.2
    dol(m,egri(BAC,(0,1,8,9,19,20)));
    g=np.array(GOV,float); g[:,0]-=nf*.25*np.clip((g[:,1]-70)/50,0,1); dol(m,egri(g,(8,9))); c=(-64,142); up=np.array([3.4,2.6]); B_=np.array(BAS,float); B_[1:-1]+=up; K_=np.array(KAS,float)+up; dol(m,egri(don(B_,c,bd))); dol(m,egri(don(K_,c,bd),(0,14)))
    # yakin kol: kalem -> bas
    el=np.array([-16.2+.4*math.sin(t*2.3),127.6+.25*math.sin(t*3.1)])*(1-od)+np.array([-21.0+ok*2.0,124.3+abs(ok)*.3])*od
    ea=math.radians(-6*(1-od)+(-9-ok*3)*od); R2=np.array([[math.cos(ea),math.sin(ea)],[-math.sin(ea),math.cos(ea)]]); bl=el+np.array([-7.3,.1])@R2
    S=np.array([-69.5,123.5]); D=ik(S,bl,27.5,25.5,-1); kol=np.zeros_like(m); uzuv(kol,S,D,6.6,4.9,.3); uzuv(kol,D,bl,4.9,3.3,.35); kol=np.maximum(kol,m*0); m=np.maximum(m,yumusat(np.maximum(kol,0),.9))
    d=(bl-D)/np.hypot(*(bl-D)); uzuv(m,bl-d*2.6,bl-d*.5,3.55,3.5)   # kol agzi
    if od<.6:
        k0=el+np.array([-5.2,5.4])@R2; k1=np.array([-7.6+.2*math.sin(t*2.3),124.0]); k0=k0+np.array([0,-1])*14*od; k1=k1+np.array([-1,-1])*12*od; uzuv(m,k0,k1+(k0-k1)*.10,.55,.55); uzuv(m,k1+(k0-k1)*.10,k1,.5,.1)
    dol(m,(EL_K*(1-od)+EL_O*od)@R2+el)
    # uzak kol: cebinde
    uzuv(m,(-76,124),(-83,104),6,5); 
    # torun
    dol(m,egri(TBC,(0,1,8,9))); tg=np.array(TG,float); dol(m,egri(tg,(6,7))); c=(-19.5,100); dol(m,egri(don(TB,c,tb))); sc=don(SAC,c,tb); dol(m,egri(sc)); 
    b=don([(-14.6,120.6)],c,tb)[0]; uzuv(m,b,b+np.array([2.1+ok*.5,1.7]),1.2,.15)
    pass
    if od>.5:
        y0_,y1_=int((250-131)*PX),int((250-117)*PX); x0_,x1_=int(80*PX),int(103*PX); m[y0_:y1_,x0_:x1_]=cv2.morphologyEx(m[y0_:y1_,x0_:x1_],cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))
    return m
H_=json.load(open('h.json')); W,H=1080,1920
def hazir(ek=''):
    A,B=(cv2.imread(f'{n}{ek}.png').astype(np.float32) for n in 'AB'); h,w=A.shape[:2]; q=lambda ad:np.float32([(x*w,y*h) for x,y in H_[ad]])
    # duvar: -110..-7 x 0..250 ; pervaz: -7..7 x 0..215
    Hd=cv2.getPerspectiveTransform(np.float32([P(-110,0),P(-7,0),P(-7,250),P(-110,250)]),q('duvar')); pm=np.zeros((h,w),np.float32); cv2.fillPoly(pm,[np.int32(q('perv'))],1.,cv2.LINE_AA)
    # pervaz dibindeki koyu serit: duvarda oran sabit devam etsin
    qd=q('duvar'); xs=int(qd[1][0]-.30*(qd[1][0]-qd[0][0])/1.03); xe=int(qd[1][0])+2; y0,y1=int(qd[2][1]),int(qd[1][1]); rt=(cv2.GaussianBlur(B,(0,0),6)/np.maximum(cv2.GaussianBlur(A,(0,0),6),8))[:,xs-60:xs].mean(1,keepdims=True); yesil=int(h*.6389); 
    for a_,b_ in ((y0,yesil-4),(yesil+6,y1-40)): rt[a_:b_]=np.median(rt[a_:b_],axis=0,keepdims=True) if a_==y0 else cv2.blur(rt[a_:b_],(1,81)).reshape(rt[a_:b_].shape)
    rt=np.minimum(rt,.55); g_=np.clip((np.arange(w)-xs)/70,0,1)[None,:,None]*(np.arange(w)[None,:,None]<=xe)*(1-pm[...,None]); ym=((np.arange(h)>y0)&(np.arange(h)<y1-30))[:,None,None]; B=np.where(ym,B*(1-g_)+A*rt*g_,B).astype(np.float32)
    # pervaz duzleminde golge kayar (derinlik farki 6.5 cm)
    kx,kz=-4.2,3.5; Hp=cv2.getPerspectiveTransform(np.float32([P(-7-kx,0-kz),P(7-kx,0-kz),P(7-kx,215-kz),P(-7-kx,215-kz)]),q('perv')); return A,B,Hd,Hp,pm[...,None],w,h
def yazi_hazir(w,h,Hd):
    from PIL import Image,ImageDraw,ImageFont
    R=np.random.RandomState(3); L=[]
    for s,x,z,fs in (('Yüksel',-101,245,23),('evladım,',-66,233.5,19),('yüksel!',-97,217,25)):
        im=Image.new('L',(GW*2,GH*2)); f=ImageFont.truetype('/home/claude/film/sb/cv-tam.ttf',int(fs*PX*2)); p=P(x,z); ImageDraw.Draw(im).text((p[0]*2,p[1]*2),s,font=f,fill=255); a=np.asarray(im.rotate(3,center=(p[0]*2,p[1]*2),resample=3)).astype(np.float32)/255; n=cv2.GaussianBlur(R.rand(*a.shape).astype(np.float32),(0,0),sigmaX=.8,sigmaY=2.2); n=(n-n.mean())/n.std(); n2=cv2.GaussianBlur(R.rand(*a.shape).astype(np.float32),(0,0),9); n2=(n2-n2.mean())/n2.std(); ic=cv2.GaussianBlur(a,(0,0),5); a=cv2.GaussianBlur(a,(0,0),2.0)*np.clip(.74+.09*n+.07*n2+.10*(1-ic),.2,1); c=np.where(a.max(0)>.05)[0]; L.append((a,c[0],c[-1]))
    return L
def ciz(t,V,Y=None,ham=False):
    A,B,Hd,Hp,pm,w,h=V; o=w/1620; g=golge(t).astype(np.float32)/255; gk=cv2.copyMakeBorder(g,0,0,0,16*PX,cv2.BORDER_CONSTANT); gor=ss(.0,1.0,t)*(.90)
    def at(M,src,bl): return cv2.GaussianBlur(cv2.warpPerspective(src,M,(w,h),flags=cv2.INTER_LINEAR),(0,0),bl*o)
    a=at(Hd,g,5.5); uz=at(Hd,g,9); y=np.linspace(0,1,h)[:,None]; a=a*(y>.6)+uz*(y<=.6) if 0 else a; b=at(Hp,gk,5.0); s=(a[...,None]*(1-pm)+b[...,None]*pm)
    yy=np.arange(h)[:,None,None]/h; s=s*np.clip((.925-yy)/.02,0,1)  # zeminde biter
    isi=1+.10*math.sin(t*.9+.5)*.5+.12*ss(3.4,5.5,t); f=B+(A-B)*(1-s*gor)*isi
    if Y:
        X=np.arange(GW*2)[None,:]; ink=np.zeros((GH*2,GW*2),np.float32)
        for (q,x0,x1),(t0,d) in zip(Y,((.65,.38),(1.05,.55),(1.68,.72))):
            k=(t-t0)/d
            if k>0: ink=np.maximum(ink,q*np.clip((x0+(x1-x0+60)*min(1,k)-X)/40,0,1))
        M2=Hd@np.diag([.5,.5,1.]); ik_=cv2.warpPerspective(ink,M2,(w,h),flags=cv2.INTER_AREA)[...,None]; f=f*(1-ik_*(1-pm)*np.array([.80,.84,.87]))
    # isikta ucusan tozlar
    Rt=np.random.RandomState(8); tz=np.zeros((h//2,w//2),np.float32)
    for i in range(70):
        x0_,y0_,r_,al_,vx,vy,fz=Rt.rand(),Rt.rand(),Rt.uniform(1.0,4.2),Rt.uniform(.25,.9),Rt.uniform(-.006,.012),Rt.uniform(-.010,.006),Rt.rand()*6.28; X_=(x0_*.72+vx*t+.006*math.sin(t*.8+fz)); Y_=(.12+y0_*.8+vy*t+.004*math.sin(t*1.1+fz)); cv2.circle(tz,(int(X_*w/2*16),int(Y_*h/2*16)),int(r_*o*16),float(al_*(.6+.4*math.sin(t*2+fz))),-1,cv2.LINE_AA,4)
    tz=cv2.resize(cv2.GaussianBlur(tz,(0,0),1.1*o+.3),(w,h))[...,None]; gun=np.clip((A-B).mean(2,keepdims=True)/90,0,1)*(1-s*gor*.8); f=f+tz*gun*np.array([70,95,115],np.float32)*.8
    # kamera: yerdeki oyuncaktan yukari
    q=ss(0,1,(t+.15)/2.6)*.85+.15*min(1,t/6); cx=.368-.008*q; cy=.765-.37*q; z=1.62-.12*q+.06*ss(3,6.2,t); ww=w/z; hh=ww*16/9; x0=min(max(cx*w-ww/2,0),w-ww); y0=min(max(cy*h-hh/2,0),h-hh); k=W/ww; f=cv2.warpAffine(f.clip(0,255).astype(np.float32),np.float32([[k,0,-x0*k],[0,k,-y0*k]]),(W,H),flags=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
    return f.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    ek=sys.argv[1] if sys.argv[1]!='-' else ''; V=hazir(ek); Y=yazi_hazir(V[5],V[6],V[2]); cv2.imwrite('/tmp/g.jpg',np.hstack([cv2.resize(ciz(float(x),V,Y),(405,720),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]))
