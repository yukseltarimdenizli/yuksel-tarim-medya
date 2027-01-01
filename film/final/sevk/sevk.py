# 92-108 sn: yukleme, gece yol, harita, Datca. sevk.py deneme <film sn..> | parca a b out (film karesi)
import sys,os; sys.path.insert(0,'/home/claude/film/final/mak'); from ort import *
import json,subprocess
D2='/home/claude/film/final/sevk/'
class Vid:
    def __init__(s,p): s.c=cv2.VideoCapture(p); s.n=-9; s.f=None
    def al(s,n):
        if n==s.n: return s.f
        if n!=s.n+1: s.c.set(1,n)
        s.f=s.c.read()[1]; s.n=n; return s.f
V1=Vid('/home/claude/film/final/mak/tir.mp4'); V2=Vid(D2+'yol2.mp4')
def net(f,g=.35): b=cv2.GaussianBlur(f,(0,0),2); return f+(f-b)*g
# --- 92: yuklu tir sahadan cikar
def yukle(t):
    n=int(round(260+t*30*.97)); f=V1.al(n).astype(np.float32); u=t/4; x0=150-70*yum(u); f=f[:, :]; r=gorunum(f,x0,0,1080); r=255*(r.clip(0,255)/255)**.86; return r*1.03
# --- 96: gercek yol goruntusu, geceye cevrilmis
KX=[(190,272,340,272),(224,254,362,254),(222,241,358,241),(182,222,320,220),(190,214,330,213),(186,217,335,216),(205,188,365,188),(233,178,400,178),(40,238,195,240)]; C=[(500,690),(530,720),(570,755),(620,800),(630,850),(620,905),(540,985),(360,1080),(300,1110)]
LM=[]
for k,((a,b,c,d),(x,y)) in enumerate(zip(KX,C)): h=90+k*16; x0,y0=max(0,x-h),max(0,y-h); s=2*h/480; LM.append((x0+a*s,y0+b*s,x0+c*s,y0+d*s))
from scipy.interpolate import CubicSpline
CS=CubicSpline(np.arange(9)*15,np.array(LM)); yil=R(5); YILDIZ=[(yil.rand()*1100,yil.rand()**1.3*430,yil.uniform(.35,1),yil.rand()*6) for _ in range(170)]
G_Y,G_X=np.mgrid[0:1440,0:1100].astype(np.float32)
def gece(t):
    x=t*30*.975; n=int(round(x)); f=V2.al(n).astype(np.float32)/255; a=CS(n); lx,ly,rx,ry=a; cx,cy=(lx+rx)/2,(ly+ry)/2; w=abs(rx-lx)
    lin=f**2.2; gr=lin.mean(2,keepdims=True)
    gok=np.clip((f[...,0]-f[...,2]+.06)*6,0,1)*np.clip((560-G_Y)/60,0,1)*(f.mean(2)>.5); gok=cv2.GaussianBlur(gok.astype(np.float32),(0,0),2.5)[...,None]
    gc=(gr*.72+lin*.28)*np.array([.155,.098,.062],np.float32)                 # ay isigi
    u=(G_Y/520)[...,None].clip(0,1); gk=np.array([.060,.026,.011],np.float32)*(1-u)+np.array([.150,.082,.045],np.float32)*u; gk=gk*(.72+.45*gr)
    o=gc*(1-gok)+gk*gok
    for (xx,yy,b,p) in YILDIZ:
        if gok[int(yy),int(xx),0]>.9: o[int(yy),int(xx)]+=b*.55*(.8+.2*math.sin(t*5+p)); o[int(yy),min(1099,int(xx)+1)]+=b*.18
    # far isigi: yolda, gidis yonunde
    v=CS(min(119,n+6))-CS(max(0,n-6)); vx,vy=(v[0]+v[2])/2,(v[1]+v[3])/2; L=math.hypot(vx,vy)+1e-3; dx,dy=vx/L,vy/L; 
    X,Y=G_X-cx,G_Y-(cy+.16*w); il=X*dx+Y*dy; ya=-X*dy+Y*dx; aci=.50*w+.42*np.maximum(il,0); m=np.exp(-(ya/aci)**2*1.5)*np.clip(il/(.25*w)+.5,0,1)*np.exp(-np.maximum(il,0)/(2.9*w)); m[G_Y<cy]*=.15
    o=o+lin*m[...,None]*np.array([.62,.92,1.15],np.float32)*1.25
    # tirin onu hafif aydinlik + farlar
    k=.5+.5*math.cos(min(1,t/4)*.4)
    for xx,yy in ((lx,ly),(rx,ry)):
        d=np.hypot(G_X-xx,G_Y-yy); o+=(np.exp(-(d/(.075*w))**2)*2.6+np.exp(-d/(.16*w))*.62+np.exp(-d/(.75*w))*.085)[...,None]*np.array([.70,.90,1.0],np.float32); o+=(np.exp(-np.abs(G_Y-yy)/(.018*w))*np.exp(-np.abs(G_X-xx)/(.85*w))*.16)[...,None]*np.array([.9,.95,1.0],np.float32)
    for j in (-.30,0,.30): d=np.hypot(G_X-(cx+j*w*1.1),G_Y-(cy-1.38*w)); o+=(np.exp(-(d/(.022*w))**2)*.9+np.exp(-d/(.06*w))*.16)[...,None]*np.array([.1,.55,1.0],np.float32)
    o=1-np.exp(-o*1.55); o=o.clip(0,1)**(1/2.2)*255
    x0=min(290,max(0,np.interp(t,[0,1,2,3,4],[120,205,225,150,20]))); r=gorunum(o.astype(np.float32),x0,105+12*t,800,cv2.BORDER_REFLECT); return r
# --- 100: harita
_h={}
def harita(t):
    if not _h:
        i=cv2.imread(D2+'harita.jpg').astype(np.float32); _h['i']=i; h,w=i.shape[:2]; P=json.load(open(D2+'harita.json')); _h['P']={k:np.array([(a*w,b*h) for a,b in v],np.float32) for k,v in P.items()}; r=R(3); K=sorted(P,key=lambda k:np.hypot(*(_h['P'][k][-1]-_h['P'][k][0]))); _h['b']={k:.30+.11*n for n,k in enumerate(K)}
        pad=np.zeros((3000,w,3),np.float32); y=(3000-h)//2; pad[y:y+h]=i; 
        for j in range(y): q=(y-j)/y; pad[j]=cv2.GaussianBlur(i[:30].mean(0,keepdims=True),(0,0),120)*(1-.6*q); pad[y+h+j if y+h+j<3000 else 2999]=cv2.GaussianBlur(i[-30:].mean(0,keepdims=True),(0,0),120)*(1-.6*q)
        for j in range(260): a=j/260; a=a*a*(3-2*a); pad[y+j]=pad[y+j]*a+pad[y-1]*(1-a); pad[y+h-1-j]=pad[y+h-1-j]*a+pad[y+h]*(1-a)
        _h['T']=pad; _h['y']=y; _h['s']=w/2400
    T=_h['T']; y=_h['y']; k0=_h['s']; D0=next(iter(_h['P'].values()))[0]+(0,y); q=yum(t/2.9)*.94+.06*t/4; w0,w1=760*k0,2270*k0; w=math.exp(math.log(w0)*(1-q)+math.log(w1)*q); qq=(w-w0)/(w1-w0); cx=D0[0]*(1-qq)+1215*k0*qq; cy=(D0[1]+20*k0)*(1-qq)+(y+690*k0)*qq; s=W/w; x0=cx-w/2; y0=cy-760/s
    f=gorunum(T,x0,y0,w,cv2.BORDER_REPLICATE); f=255*(f.clip(0,255)/255)**.80*1.05; Lg=np.zeros((H,W),np.float32); uc=[]
    for k,P in _h['P'].items():
        e=(t-_h['b'][k])/1.15
        if e<=0: continue
        e=min(1,e); g=1-(1-e)**2.2; p=(P+(0,y)-(x0,y0))*s; u=np.linspace(0,24,121); pp=np.stack([np.interp(u,np.arange(25),p[:,0]),np.interp(u,np.arange(25),p[:,1])],1); m=max(2,int(121*g)); cv2.polylines(Lg,[np.round(pp[:m]*16).astype(np.int32)],False,1.0,4,cv2.LINE_AA,4); uc.append((pp[m-1],e))
    Lg=np.clip(Lg,0,1); b1=cv2.GaussianBlur(Lg,(0,0),5); b2=cv2.resize(cv2.GaussianBlur(cv2.resize(Lg,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),9),(W,H))
    f=f*(1+b2[...,None]*np.array([2.2,4.2,6.5],np.float32)); add=Lg[...,None]*np.array([120,205,255],np.float32)+b1[...,None]*np.array([30,125,235],np.float32)*1.15+b2[...,None]*np.array([8,55,130],np.float32)
    for (x,yy),e in uc:
        r=34; x1,y1=int(x)-r,int(yy)-r
        if x1<0 or y1<0 or x1+2*r>=W or y1+2*r>=H: continue
        YY,XX=np.mgrid[0:2*r,0:2*r]; d=np.hypot(XX+x1-x,YY+y1-yy); pul=1+.5*math.exp(-max(0,t-3)*2)*(e>=1); add[y1:y1+2*r,x1:x1+2*r]+=(np.exp(-(d/5.0)**2)*1.0+np.exp(-d/8)*.5*pul)[...,None]*np.array([150,215,255],np.float32)
        if e>=1:
            pass
    x,yy=(D0-(x0,y0))*s; YY,XX=np.ogrid[0:H,0:W]; d=np.hypot(XX-x,YY-yy).astype(np.float32); add+=(np.exp(-(d/11)**2)*1.3+np.exp(-d/30)*.75+np.exp(-d/110)*.22)[...,None]*np.array([110,195,255],np.float32)*min(1,t*3+.4)
    hl=(t*.75)%1; add+=(np.exp(-((d-(20+150*hl))/5)**2)*(1-hl)*.5)[...,None]*np.array([90,180,255],np.float32)
    return 255-(255-f.clip(0,255))*np.exp(-add/255*1.25)
# --- 104: Datca
_d=[]
def datca(t):
    if not _d: i=cv2.imread(D2+'datca4.png').astype(np.float32); i=i[150*4:1216*4]; _d.append(i)
    q=yum((t-.2)/2.6)*.92+.08*t/4; w=2420+430*q; x0=14+6*q; f=gorunum(_d[0],x0,60-52*q,w,cv2.BORDER_REFLECT); f=255*(f.clip(0,255)/255)**.90
    s=W/w; x,y=(265*4+6-x0)*s,((625-150)*4-(60-52*q))*s; on=max(0,math.sin(t*2*math.pi*1.45))**.5
    if on>0: YY,XX=np.ogrid[0:H,0:W]; d=np.hypot((XX-x)*1.3,YY-y); f=255-(255-f)*(1-(np.exp(-(d/24)**2)*.75+np.exp(-d/46)*.38)[...,None]*on*np.array([.10,.62,1.0]))
    return f.astype(np.float32)
S=[(92,96,yukle,('BUGÜN','YÜKLENİR')),(96,100,gece,('GECE','YOLA ÇIKAR')),(100,104,harita,('NEREDE','LAZIMSA')),(104,108,datca,('ORADA','OLUR'))]
def katman():
    p=D2+'yazi.npz'
    if os.path.exists(p): return np.load(p)
    from playwright.sync_api import sync_playwright
    BAR=''.join(f"@font-face{{font-family:Bar;font-weight:800;font-style:italic;src:url('file:///home/claude/yuksel-tarim-medya/motor/assets/font/barlow-condensed-{s}-800-italic.woff2');unicode-range:{u}}}" for s,u in (('latin-ext','U+0100-02AF,U+1E00-1EFF'),('latin','U+0000-00FF,U+0131,U+2019'))); O={}
    with sync_playwright() as q:
        b=q.chromium.launch(); pg=b.new_page(viewport={'width':720,'height':1280},device_scale_factor=1.5)
        for i,s in enumerate(S):
            for k,(h,y,c) in enumerate(((s[3][0],856,'#fff'),(s[3][1],962,'#ffcb2e'))):
                open('/tmp/t2.html','w').write(f"<meta charset=utf8><style>{BAR}*{{margin:0}}body{{width:720px;height:1280px;background:transparent}}div{{position:absolute;left:0;right:0;top:{y}px;text-align:center;font:italic 800 110px/1.02 Bar;color:{c};letter-spacing:-1px;text-shadow:0 6px 22px rgba(0,0,0,.6)}}</style><div>{h}</div>")
                pg.goto('file:///tmp/t2.html'); pg.wait_for_timeout(350); pg.screenshot(path='/tmp/t2.png',omit_background=True); a=cv2.imread('/tmp/t2.png',-1).astype(np.float32); a[...,:3]*=a[...,3:]/255; a[...,3]/=255; O[f'{k}{i}']=a.astype(np.float16)
        b.close()
    np.savez_compressed(p,**O); return np.load(p)
GR=np.clip((np.arange(H)-1117)/390,0,1).astype(np.float32)[:,None,None]; GR=GR*GR*(3-2*GR)*.90; YES=np.array([18,32,6],np.float32); VG=(1-.16*np.clip(((np.mgrid[0:H,0:W][1]/W-.5)**2+(np.mgrid[0:H,0:W][0]/H-.5)**2)*2,0,1)[...,None]).astype(np.float32); KT={}
def zoom(f,z): return cv2.warpAffine(f.astype(np.float32),np.float32([[z,0,.5*W*(1-z)],[0,z,.42*H*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR)
def kare(n):
    T=n/30; i=next(j for j,s in enumerate(S) if s[0]*30<=n<s[1]*30); t=T-S[i][0]; f=S[i][2](t)
    if i<2: p=math.exp(-t*13); f=zoom(f,1+.055*p) if p>.02 else f; f=f+(255-f)*(.34 if i==0 else .10)*math.exp(-t*24)
    elif i==3: f=f+(255-f)*.55*math.exp(-t*5)
    a=cik((t-.12)/.3); f=f*(1-GR*a)+YES*GR*a
    for k,b in ((0,.12),(1,.34)):
        a=cik((t-b)/.3)
        if a<=0: continue
        if (k,i) not in KT: KT[k,i]=_K[f'{k}{i}'].astype(np.float32)
        s=1+.14*(1-a); q=cv2.warpAffine(KT[k,i],np.float32([[s,0,W/2*(1-s)],[0,s,1400*(1-s)+(1-a)*80]]),(W,H)); f=f*(1-q[...,3:]*a)+q[...,:3]*a
    return (f*VG).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    _K=katman()
    if sys.argv[1]=='deneme': L=[kare(int(round(float(x)*30))) for x in sys.argv[2:]]; cv2.imwrite('/tmp/k.jpg',np.hstack([cv2.resize(l,(405,720),interpolation=cv2.INTER_AREA) for l in L])); cv2.imwrite('/tmp/a.png',L[0])
    else:
        a,b,c=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','10','-preset','veryfast','-pix_fmt','yuv444p',c+'.tmp.mkv'],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(kare(n).tobytes())
        p.stdin.close(); r=p.wait(); os.replace(c+'.tmp.mkv',c) if r==0 else 0; print(c,r)
