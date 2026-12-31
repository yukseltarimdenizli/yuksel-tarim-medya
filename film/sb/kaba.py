import cv2,numpy as np,subprocess,sys,math,html
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS=720,1280,30; F='/home/claude/film/'; SB=F+'sb/'; MZ='/home/claude/yuksel-tarim-medya/dayi_ses/28ek/foto/'
R=np.random.RandomState; kis=lambda x:max(0.,min(1.,x)); yum=lambda t:(lambda t:t*t*(3-2*t))(kis(t)); cik=lambda t:1-(1-kis(t))**3
def res(p,pos=(.5,.5)):
    im=cv2.imread(p); h,w=im.shape[:2]; s=max(W/w,H/h); nw,nh=int(w*s+.5),int(h*s+.5); x=int((nw-W)*pos[0]); y=int((nh-H)*pos[1]); k=2 if s<2.2 else 1.5
    b=cv2.resize(im,(int(nw*k),int(nh*k)),interpolation=cv2.INTER_AREA if s*k<1 else cv2.INTER_CUBIC); return b[int(y*k):int((y+H)*k),int(x*k):int((x+W)*k)]
def kb(im,cx,cy,z,dx=0,dy=0,r=0):
    """cx,cy: 0-1 odak, z: yakinlik"""
    h,w=im.shape[:2]; s=W/w*z; cx=min(max(cx,.5/z),1-.5/z); cy=min(max(cy,.5/z),1-.5/z); c,q=math.cos(r)*s,math.sin(r)*s
    M=np.float32([[c,-q,W/2-(c*cx*w-q*cy*h)+dx],[q,c,H/2-(q*cx*w+c*cy*h)+dy]]); return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
el=lambda t,a=2.2:(a*(math.sin(t*1.7)+.5*math.sin(t*2.9+1)),a*(math.sin(t*1.3+2)+.5*math.sin(t*3.3)))
def okuv(t0,t1):
    c=cv2.VideoCapture(F+'yv/v.mp4'); c.set(cv2.CAP_PROP_POS_MSEC,t0*1000); L=[]
    while len(L)<int((t1-t0)*30)+2:
        ok,f=c.read(); 
        if not ok: break
        L.append(f)
    return L
def al(L,u):
    x=u*(len(L)-1); i=int(x); a=x-i; return L[i] if a<.05 or i+1>=len(L) else cv2.addWeighted(L[i],1-a,L[i+1],a,0)
def png(p): a=np.asarray(Image.open(p).convert('RGBA').resize((W,H),3)).astype(np.float32); return a[...,2::-1].copy(),a[...,3:]/255
def bind(f,rgb,a): return (f*(1-a)+rgb*a).clip(0,255).astype(np.uint8)
fb=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-MediumItalic.ttf',s)
# yazi katmanlari (chromium ile, onaylanan yazi tarzi)
def katmanlar(L):
    from playwright.sync_api import sync_playwright
    BAR=''.join(f"@font-face{{font-family:Bar;font-weight:800;font-style:italic;src:url('file:///home/claude/yuksel-tarim-medya/motor/assets/font/barlow-condensed-{s}-800-italic.woff2');unicode-range:{u}}}" for s,u in (('latin-ext','U+0100-02AF,U+1E00-1EFF'),('latin','U+0000-00FF,U+0131,U+2019')))
    O={}
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':W,'height':H})
        for k,h in L.items():
            open(SB+'t.html','w').write(f"<meta charset=utf8><style>{BAR}*{{margin:0}}body{{width:{W}px;height:{H}px;background:transparent}}.z{{position:absolute;left:46px;right:46px;text-align:center;font:500 italic 45px/1.3 Poppins;color:#fff;text-shadow:0 2px 5px rgba(0,0,0,.9),0 0 22px rgba(0,0,0,.65);text-wrap:balance}}.u{{position:absolute;left:0;right:0;text-align:center;font:italic 800 122px/1.02 Bar;color:#fff;letter-spacing:-1px;text-shadow:0 6px 22px rgba(0,0,0,.6)}}.m{{position:absolute;left:0;right:0;text-align:center}}.m b{{display:inline-block;background:#ffcb2e;transform:skewX(-12deg);padding:0 28px 6px}}.m i{{display:block;transform:skewX(12deg);font:italic 800 62px/1.2 Bar;color:#0f4527}}.t{{position:absolute;left:0;right:0;text-align:center;font:italic 800 78px/1.1 Bar;color:#ffcb2e;text-shadow:0 4px 14px rgba(0,0,0,.7)}}.t small{{display:block;font-size:43px;color:#fff;margin-top:8px}}</style>{h}"); pg.goto('file://'+SB+'t.html'); pg.wait_for_timeout(120); pg.screenshot(path=SB+'t.png',omit_background=True); a=np.asarray(Image.open(SB+'t.png').convert('RGBA')).astype(np.float32); al_=a[...,3:]/255; O[k]=(a[...,2::-1].copy(),al_)
        b.close()
    return O
def yaz(f,K,a,dy=0,s=1):
    if a<=0: return f
    c,m=K
    if dy or s!=1:
        M=np.float32([[s,0,W/2*(1-s)],[0,s,1000*(1-s)+dy]]); c=cv2.warpAffine(c,M,(W,H)); m=cv2.warpAffine(m,M,(W,H))[...,None]
    y=np.where(m[...,0].max(1)>0)[0]
    if len(y)==0: return f
    y0,y1=y[0],y[-1]+1; f=f.copy(); f[y0:y1]=bind(f[y0:y1],c[y0:y1],m[y0:y1]*a); return f
G_=np.clip((np.arange(H)-745)/260,0,1)[:,None,None]*.86; YES=np.array([18,32,6],np.float32)
def zemin(f,a): return bind(f,YES,G_*a)
def tane(f,P,renk,boy,yon=None):
    for i in range(len(P)):
        x,y=P[i]; 
        if -20<x<W+20 and -20<y<H+20:
            c=tuple(int(q) for q in renk[i])
            if yon is None: cv2.ellipse(f,((float(x),float(y)),(boy[i]*2.2,boy[i]*1.4),(i*37)%180),c,-1,cv2.LINE_AA)
            else: dx,dy=yon[i]; cv2.line(f,(int(x*8),int(y*8)),(int((x+dx)*8),int((y+dy)*8)),c,max(1,int(boy[i])),cv2.LINE_AA,3)
    return f
def toz(f,cx,cy,rad,g,t,s=1):
    r=R(s); n=cv2.resize(cv2.GaussianBlur(r.rand(40,24).astype(np.float32),(0,0),1.6),(W,H)); n=(n-n.min())/(n.max()-n.min()); Y,X=np.ogrid[0:H,0:W]; m=np.clip(1-np.hypot((X-cx)/rad,(Y-cy)/(rad*.5)),0,1)**1.2*np.clip(n*1.7-.3,0,1)*g; return bind(f,np.array([168,192,212],np.float32),m[...,None])
# ---- sahneler: (bas, bitis, cizici(u,t), soz, urun, marka, soz_y)
I={}
def g(k,p,pos=(.5,.5)): 
    if k not in I: I[k]=res(p,pos)
    return I[k]
def sabit(k,p,a,b,pos=(.5,.5),e=yum): 
    def c(u,t): q=e(u)*.75+u*.25; v=[a[i]+(b[i]-a[i])*q for i in range(3)]; return kb(g(k,p,pos),*v,*el(t))
    return c
def videoc(k,t0,t1,crop=None):
    def c(u,t):
        if k not in I: I[k]=okuv(t0,t1)
        f=al(I[k],u)
        if crop: x,y,w=crop[:3]; 
        if crop: x=x+(crop[3]-x)*u; y=y+(crop[4]-y)*u; h=w*16/9; M=np.float32([[W/w,0,-x*W/w],[0,W/w,-y*W/w]]); f=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC)
        return f
    return c
RD=[163,238,540,1016]; DK=[163,240,548,1096]
def kapi(u,t):
    if 'kap' not in I:
        a=cv2.imread(SB+'k8k.jpg'); b=cv2.imread(SB+'k8.jpg'); I['kap']=(a,b); I['yv']=okuv(14.0,22.0)
    a,b=I['kap']; x0,y0,x1,y1=RD; th=math.radians(100)*cik((t-.45)/2.0); v=al(I['yv'],kis(t/5)*.30)
    rh=y1-y0; vw=int(rh*W/H); k=cv2.resize(v,(vw,rh),interpolation=cv2.INTER_AREA); ox=(x0+x1)//2-vw//2; o=b.copy(); s=max(x0-ox,0); o[y0:y1,x0:x1]=k[:,s:s+(x1-x0)]
    q=cik((t-.45)/1.6); oda=a.astype(np.float32)*(1-q)+b.astype(np.float32)*q; m=np.zeros((H,W,1),np.float32); m[y0:y1,x0:x1]=1; f=(oda*(1-m)+o*m)
    if th<math.radians(97):
        X0,Y0,X1,Y1=DK; lx=X0+(X1-X0)*(1-math.cos(th)); e=1+.32*math.sin(th); cy=(Y0+Y1)/2-60; hy0=cy-(cy-Y0)/e; hy1=cy+(Y1-cy)/e; M=cv2.getPerspectiveTransform(np.float32([[X0,Y0],[X1,Y0],[X1,Y1],[X0,Y1]]),np.float32([[lx,hy0],[X1,Y0],[X1,Y1],[lx,hy1]])); d=cv2.warpPerspective(a,M,(W,H)); dm=np.zeros((H,W),np.float32); cv2.fillConvexPoly(dm,np.int32([[lx,hy0],[X1,Y0],[X1,Y1],[lx,hy1]]),1,cv2.LINE_AA); f=f*(1-dm[...,None])+d.astype(np.float32)*(1-.62*math.sin(th))*dm[...,None]
    f=f.clip(0,255).astype(np.uint8); z=1+(H/rh-1)*yum((t-2.0)/3.0)**1.2; cx,cy=(x0+x1)/2,(y0+y1)/2; p=yum((t-2.0)/3.0); fx=W/2+(cx-W/2)*1; M=np.float32([[z,0,W/2*p+cx*(1-p)-cx*z],[0,z,H/2*p+cy*(1-p)-cy*z]]); f=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    pr=.5*math.exp(-((t-1.2)/.5)**2); return np.clip(f+pr*np.array([90,150,190]),0,255).astype(np.uint8)
def ucus(u,t): 
    if 'yv' not in I: I['yv']=okuv(14.0,22.0)
    return al(I['yv'],.30+.70*u)
def filizli(u,t): return kb(g('filiz',SB+'filiz_v.jpg'),.42,.62-.12*yum(u),1.55-.5*yum(u),*el(t))
r=R(5); MB=[(r.uniform(0,W),r.uniform(-H,0),r.uniform(500,900),r.uniform(3,6.5)) for _ in range(150)]
def mibzer(u,t):
    f=kb(g('mib',MZ+'IMG_2076.jpg',(.36,.5)),.40+.2*u,.5,1.12+.06*u,*el(t)); P=[];C=[];B=[]
    for x,y,v,b in MB: P.append((x+t*18,(y+v*t*1.25)%(H*1.5)-150)); C.append((70+b*8,150+b*8,205+b*5)); B.append(b)
    return tane(f,P,C,B)
r=R(6); SL=[(r.rand(),r.gauss if False else r.normal(0,1),r.normal(0,1),r.uniform(2,4.5),r.choice(3)) for _ in range(420)]
def silaj(u,t):
    z=1.03+.08*yum(u); f=kb(g('sil',SB+'c_silaj.jpg'),.5,.42,z); P=[];C=[];B=[];Y=[]; ox,oy=(215,62); sx=(ox/W-.5)*W*z+W/2; sy=(oy/H-max(.42,.5/z))*H*z+H/2; g0=kis((t-.4)/.5)
    for a,b,c,d,k in SL:
        q=((t*1.15+a)%1.0); 
        if t*1.15+a<1.0+.4 and q>g0*1.1: continue
        x=sx-520*q+b*70*q; y=sy-20*q+560*q*q+c*70*q; P.append((x,y)); Y.append((-9-6*b*.3,6*q+c*3)); C.append(((40,150,95),(60,190,150),(35,120,60))[k]); B.append(d)
    return tane(f,P,C,B,Y)
r=R(7); GR=[(r.rand(),r.randint(3),r.normal(0,.24),r.normal(0,.07),r.uniform(2.4,5.6),r.randint(5)) for _ in range(2700)]
def izel(u,t):
    f=kb(g('iz',SB+'c_iz.jpg'),.5,.5,1.0,0,0); L=[]
    for a,kol,da,dr,b,c in GR:
        h=(a-t*.42)%1.0; bas=kis((t-.1)/1.2)
        if h<1-bas*1.15 and t<1.3: continue
        ac=2*math.pi*((1-h)*1.6+kol/3+t*.55)+da; rr=(.17+.95*h**.85+dr)*265; x=345+math.cos(ac)*rr; d=math.sin(ac); y=722-h*760+d*rr*.20; L.append((d,x,y,ac,b*(1+.25*d),c))
    L.sort(); P=[(q[1],q[2]) for q in L]; ren=((60,160,215),(40,175,240),(25,140,235),(60,140,95),(85,200,225)); C=[tuple(v*(.72+.28*(q[0]+1)/2) for v in ren[q[5]]) for q in L]
    for q,p,c in zip(L,P,C):
        if q[5] in (1,2): cv2.circle(f,(int(p[0]*8),int(p[1]*8)),int(q[4]*8),c,-1,cv2.LINE_AA,3)
        else: dx,dy=-math.sin(q[3])*9,math.cos(q[3])*3; cv2.line(f,(int(p[0]-dx),int(p[1]-dy)),(int(p[0]+dx),int(p[1]+dy)),c,2,cv2.LINE_AA)
    z=1.0+.05*yum(u); return cv2.warpAffine(f,np.float32([[z,0,W/2*(1-z)],[0,z,H*.55*(1-z)-70]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
def yerden(k,sat,yon):
    def c(u,t):
        if k not in I: I[k]=(cv2.resize(cv2.imread(F+('yv/015.jpg' if k=='hz' else 'yv/018.jpg')),(W,H)),*png(SB+('hazir.png' if k=='hz' else 'ok.png')))
        b,rgb,a=I[k]; f=b.copy(); sr=0
        if k=='hz':
            for (y0,y1,bs) in sat:
                e=cik((t-bs)/.75); 
                if t<bs: continue
                d=int((1-e)*(y1-y0)); m=np.zeros_like(a); c2=np.zeros_like(rgb); n=y1-y0-d
                if n>0: m[y0+d:y1]=a[y0:y0+n]; c2[y0+d:y1]=rgb[y0:y0+n]
                f=bind(f,c2,m); f=toz(f,W*.5,y1-20,360,.55*math.exp(-max(0,t-bs-.2)*1.5),t,int(bs*10)+3); sr+=9*math.exp(-abs(t-bs-.35)*4)
        else:
            e=yum((t-.35)/2.0); x=np.arange(W)[None,:]-np.arange(H)[:,None]*.35; lo,hi=(60-860*.35),(640-380*.35); fr=lo+(hi-lo+60)*e; m=np.clip((fr-x)/26,0,1)[...,None].astype(np.float32); f=bind(f,rgb+((1-np.clip(np.abs(fr-x)/40,0,1))*110*(e<.99))[...,None],np.clip(a*m,0,1)); f=toz(f,150,800,300,.6*math.exp(-max(0,t-.5)*1.1)*(t>.25),t,4); sr=7*math.exp(-abs(t-.6)*2.5)
        z=1.04+.10*yum(u); return kb(f,.5,.5,z,sr*math.sin(t*61),sr*math.cos(t*53))
    return c
def pulluk(u,t):
    f=kb(g('kal',F+'y_kalk.jpg',(.41,.5)),.5,.52,1.22-.18*cik(u),*[5*math.exp(-t*1.4)*math.sin(t*k) for k in (55,63)]); return toz(f,W*.5,900,420,.4*math.exp(-t*1.1),t,8)
def romork(u,t):
    import tandem; q=yum((t-.55)/3.9); im,pay=tandem.ciz(33*q); hh,ww=im.shape[:2]; p=yum((t-.3)/4.2); x0=95+(ww-95-1330-15)*p; gw=1330-20*p; s=W/gw; yk=pay+950 # teker alti
    e=el(t,1.2); f=cv2.warpAffine(im,np.float32([[s,0,-x0*s+e[0]],[0,s,790-yk*s+e[1]]]),(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE); y=int(790+240*s); n=110
    for a in range(y,H,n): m=min(n,H-a); f[a:a+m]=f[y-n:y][::-1][:m] if ((a-y)//n)%2==0 else f[y-n:y][:m]
    return f
def elyazi(u,t):
    if 'k2y' not in I:
        b=g('k2',SB+'k2.jpg'); h,w=b.shape[:2]; I['k2y']=[]
        for s,(x,y),fs in (('Yüksel',(.05,.268),196),('evladım,',(.07,.336),176),('yüksel!',(.09,.398),210)):
            m=Image.new('L',(w,h)); fo=ImageFont.truetype(SB+'cv-tam.ttf',fs); ImageDraw.Draw(m).text((x*w,y*h),s,font=fo,fill=255); m=m.rotate(3,center=(x*w,y*h),resample=3); a=np.asarray(m).astype(np.float32)/255; n=cv2.resize(R(3).rand(h//3,w//3).astype(np.float32),(w,h)); a=cv2.GaussianBlur(a,(0,0),1.1)*(.62+.38*n); xs=np.where(a.max(0)>.05)[0]; I['k2y'].append((a,xs[0],xs[-1]))
    im=g('k2',SB+'k2.jpg').astype(np.float32); X=np.arange(im.shape[1])[None,:]
    for (a,x0,x1),(b,s) in zip(I['k2y'],((.75,.42),(1.2,.60),(1.9,.70))):
        q=kis((t-b)/s)
        if q>0: im*=1-(a*np.clip((x0+(x1-x0+30)*q-X)/14,0,1))[...,None]*.80*np.array([.86,.93,1.0],np.float32)
    q=yum(u*1.25)*.75+kis(u*1.25)*.25; A=(.25,.95,1.9);B=(.40,.34,1.5); return kb(im.clip(0,255).astype(np.uint8),*[A[i]+(B[i]-A[i])*q for i in range(3)],*el(t))
def gece(u,t):
    f=kb(g('gc',F+'kare/c1.jpg',(.47,.5)),.52,.53,1.0+.35*yum(u)).astype(np.float32); gr=f.mean(2,keepdims=True); f=(gr+(f-gr)*.5)*.36*np.array([1.45,1.05,.82]); z=1+.35*yum(u); x,y=W/2+(.53-max(.52,0))*W*z,H/2+(.545-.53)*H*z; Y,X=np.ogrid[0:H,0:W]; d=np.hypot(X-x,(Y-y)); f+=(np.exp(-d/16)*1.3+np.exp(-d/75)*.55)[...,None]*np.array([110,190,255]); return f.clip(0,255).astype(np.uint8)
def logof(u,t):
    if 'lg' not in I:
        c=cv2.VideoCapture('/mnt/user-data/outputs/Yuksel Tarim logo filmi.mp4'); L=[]
        while 1:
            ok,f=c.read()
            if not ok: break
            L.append(cv2.resize(f,(W,H),interpolation=cv2.INTER_AREA))
        I['lg']=L
    return I['lg'][min(len(I['lg'])-1,int(t*30))]
def yazi(u,t):
    import yazan; return yazan.ciz(t)
def basak(u,t):
    import yazan
    if 'bsz' not in I:
        n=cv2.INTER_AREA; I['bsz']=yazan.ciz(8.0)
    n=min(112,int(t*30+.5)); q=cv2.imread(SB+f'bs/{n:04d}.png',-1).astype(np.float32); q[...,:3]*=q[...,3:]/255; q=cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC) if q.shape[1]!=W else q; w,h=W/1.18,H/1.18; x0,y0=.47*W-w/2,min(H-h,.74*H-h/2); q=cv2.warpAffine(q,np.float32([[1.18,0,-x0*1.18],[0,1.18,-y0*1.18]]),(W,H),flags=cv2.INTER_CUBIC).clip(0,255); a=q[...,3:]/255; f=(I['bsz']*(1-a)+q[...,:3]).clip(0,255).astype(np.uint8)
    p=yum(t/6); f=kb(f,.5+.02*p,.5-.03*p,1+.07*p)
    if t>3.3: # parilti: altin uzerinden gecen isik
        X=np.arange(W)[None,:]+np.arange(H)[:,None]*.5; g=np.exp(-((X-(100+(t-3.3)*760))/55)**2)[...,None]; al_=np.clip((f[...,2:3].astype(np.float32)-f[...,0:1]-85)/60,0,1)*(np.arange(H)[:,None,None]<930); f=(f+g*al_*95).clip(0,255).astype(np.uint8)
    return f
S=[(0,5,sabit('k1',SB+'k1.jpg',(.5,.55,1.5),(.5,.5,1.05)),'Dedem her bahar boyumu bu kapıya çizerdi.'),
(5,11,elyazi,'“Yüksel,” derdi. “Yüksel ki tarlanın öbür ucunu göresin.”'),
(11,15,sabit('thm',SB+'tohum_v.jpg',(.5,.9,1.6),(.5,.22,1.5)),'Aynı bahar, toprağın altında bir tohum da beklerdi.'),
(15,19,filizli,'O da yükselirdi.'),
(19,24,sabit('k6',SB+'k6.jpg',(.6,.85,1.45),(.5,.5,1.05)),'Bir gün, dedemin çizgisini geçtim.'),
(24,28,sabit('k7',SB+'k7.jpg',(.5,.55,1.0),(.42,.60,1.5)),'O gün, anahtarı bana verdi.'),
(28,33,kapi,'Kapı açıldı…'),(33,38,ucus,''),
(38,43,videoc('s9',5.2,8.7),'Göz alabildiğine makine.'),
(43,48,pulluk,'Toprağı çeviren…','PULLUK',''),(48,52,mibzer,'…tohumu eken…','MİBZER','ÖZTUNÇ'),(52,55,videoc('rot',49.8,52.4),'…toprağı ufalayan…','ROTOVATÖR',''),
(55,59,sabit('gub',SB+'c_gubre.jpg',(.38,.42,1.18),(.62,.46,1.10)),'…toprağı besleyen…','KATI GÜBRE<br>DAĞITMA',''),(59,63,silaj,'…mısırı biçen…','SİLAJ<br>MAKİNESİ',''),
(63,67,videoc('ls',11.9,13.2,(150,440,470,250,460)),'…yükü çeken…','TRAKTÖR','LS TRACTOR'),(67,73,izel,'…sürüyü doyuran…','YEM KARMA','İZELMAK'),(73,79,romork,'…hasadı taşıyan…','RÖMORK','SER-SED'),
(79,86,yazi,''),(86,92,basak,''),
(92,96,sabit('sev','/home/claude/yuksel-tarim-medya/isletme/sevkiyat.jpg',(.42,.45,1.12),(.6,.42,1.25),(.38,.5)),'Bugün yüklenir…'),(96,100,gece,'…gece yola çıkar…'),
(100,104,sabit('hrt',SB+'harita_v.jpg',(.32,.62,1.9),(.55,.5,1.08)),'…nerede lazımsa…'),(104,108,sabit('dat',SB+'c_datca.jpg',(.4,.5,1.12),(.62,.46,1.2)),'…orada olur.'),
(108,113,sabit('k22',SB+'k22.jpg',(.55,.72,1.7),(.55,.58,1.25)),'Şimdi o kapıya ben çiziyorum.'),(113,120,logof,'')]
TS={19:('BUGÜN','YÜKLENİR'),20:('GECE','YOLA ÇIKAR'),21:('NEREDE','LAZIMSA'),22:('ORADA','OLUR')}
LD={}
def logo3(f,n,s,a):
    if n not in LD:
        q=np.asarray(Image.open(F+f'logo5/dn/{n:04d}.png').convert('RGBA')).astype(np.float32); q=q.copy(); q[...,:3]*=q[...,3:]/255; LD[n]=q
    q=LD[n]; h,w=q.shape[:2]; M=np.float32([[s,0,W/2-w*s/2],[0,s,318-h*s/2]]); q=cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_LINEAR); al_=q[...,3:]/255; g=cv2.GaussianBlur(np.roll(al_[...,0],9,0),(0,0),9)[...,None]*.5*a; f=f*(1-g)+np.array([35,15,0],np.float32)*g; return (f*(1-al_*a)+q[...,2::-1]*a).clip(0,255).astype(np.uint8)
def etiket(f,L,cx,cy,s,a):
    if a<=0: return f
    h,w=L.shape[:2]; M=np.float32([[s,0,cx-w*s/2],[0,s,cy-h*s/2]]); q=cv2.warpAffine(L*np.concatenate([np.ones((1,1,3))/1,np.ones((1,1,1))],2).astype(np.float32),M,(W,H),flags=cv2.INTER_LINEAR,borderValue=(0,20,10,0)); return bind(f,q[...,2::-1],q[...,3:]/255*a)
def main(sec=None,par=None):
    L={}
    for i,s in enumerate(S):
        ur=s[4] if len(s)>4 else ''; mk=s[5] if len(s)>5 else ''; iki='<br>' in ur
        if i in TS: L[f'u{i}']=f"<div class=u style='top:880px;font-size:104px'>{TS[i][0]}</div><div class=u style='top:985px;font-size:104px;color:#ffcb2e'>{TS[i][1]}</div>"
        if 0: L[f'z{i}']=f"<div class=z style='bottom:{H-(1130 if not ur else (798 if iki or mk else 860))}px'>{html.escape(s[3])}</div>"
        if ur: L[f'u{i}']=f"<div class=u style='top:{820 if iki else (830 if mk else 890)}px;{'font-size:108px' if iki else ''}'>{ur}</div>"
        if mk: L[f'm{i}']=f"<div class=m style='top:966px'><b><i>{mk}</i></b></div>"
    L['ad']="<div class=u style='top:150px;font-size:118px'>YÜKSEL TARIM</div><div class=u style='top:270px;font-size:88px;color:#ffcb2e'>DENİZLİ</div>"
    L['tel']="<div class=t style='top:1035px;font-size:68px'>0543 509 19 01 · 0535 601 99 17<small>www.yukseltarimdenizli.com.tr</small></div>".replace('68px','56px'); L['slg']="<div class=z style='top:120px;font-size:47px'>Emek veren yükselir.</div>"
    K=katmanlar(L); VG=1-.22*np.clip(((np.mgrid[0:H,0:W][1]/W-.5)**2+(np.mgrid[0:H,0:W][0]/H-.5)**2)*2,0,1)[...,None]
    if sec is None: p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p',SB+f'p{par[0]}.mp4'],stdin=subprocess.PIPE)
    onc=None
    for n in (range(par[1],par[2]) if sec is None else sec):
        T=n/30; i=next(j for j,s in enumerate(S) if s[0]<=T<s[1]); s=S[i]; t=T-s[0]; d=s[1]-s[0]; f=s[2](t/d,t); ur=len(s)>4 and s[4]
        if i not in (6,24): f=(f*VG).astype(np.uint8)
        if ur: a=cik((t-.15)/.35); f=zemin(f,a); f=yaz(f,K[f'u{i}'],a,(1-a)*70,1+.12*(1-a)); 
        if len(s)>5 and s[5]: a=cik((t-.5)/.3); f=yaz(f,K[f'm{i}'],a,(1-a)*50)
        if i in TS: a=cik((t-.35)/.4); f=zemin(f,a*.9); f=yaz(f,K[f'u{i}'],a,(1-a)*50)
        if i==7:
            n3=min(26,int((t-1.75)*30)); f=logo3(f,n3,1+.05*yum((t-1)/4),yum((d-t)/.35)) if n3>=0 else f
        if i==24: f=yaz(f,K['tel'],yum((t-4.2)/.6)); f=yaz(f,K['slg'],yum((t-3.7)/.6))
        if i not in (7,) and t<.2 and onc is not None and i>0 and i in (1,2,3,4,5,22,23,24): f=cv2.addWeighted(onc,1-t/.2,f,t/.2,0)
        if T<.5: f=(f*yum(.35+T/.5)).astype(np.uint8)
        if d-t<=1.01/30: onc=f.copy()
        if sec is None: p.stdin.write(f.tobytes())
        else: cv2.imwrite(f'{SB}kn/{n:04d}.jpg',f)
    if sec is None: p.stdin.close(); print(p.wait())

if __name__=='__main__':
    import os; os.makedirs(SB+'kn',exist_ok=True); main(None,(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))) if sys.argv[1:2]==['parca'] else main([int(float(x)*30) for x in sys.argv[1:]])
