# 38-79 sn makine sahneleri: makfilm.py parca <film_kare_bas> <son> <cikti> | deneme <sn...>
from ort import *
sys.path[:0]=['/home/claude/film/final/kapi','/home/claude/film/final/silaj','/home/claude/film/final/izel','/home/claude/film/sb']
import comp as kp, subprocess
def drone(a,b):
    def f(t,d): x=a+(b-a)*t/d; return kp.saha(x/30).clip(0,255)
    return f
DS=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); _ls={}
def ls(t,d):
    x=72+48*min(1,t/2.0); i=int(x); a=x-i
    def o(n):
        if n not in _ls:
            _ls[n]=cv2.imread(D+f'ls/{n:04d}.jpg')
            for k in [k for k in _ls if k<n-3]: del _ls[k]
        return _ls[n]
    A=o(i)
    if a<.03: f=A
    else:
        B=o(i+1); s=cv2.resize; ga,gb=(cv2.cvtColor(s(q,(540,832),interpolation=cv2.INTER_AREA),6) for q in (A,B)); F_,G_=DS.calc(ga,gb,None),DS.calc(gb,ga,None); F_,G_=(s(q,(1080,1664))*2 for q in (F_,G_)); Y,X=np.mgrid[0:1664,0:1080].astype(np.float32); p=cv2.remap(A,X-a*F_[...,0],Y-a*F_[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); q=cv2.remap(B,X-(1-a)*G_[...,0],Y-(1-a)*G_[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        wa=((X-a*F_[...,0]<1080)&(X-a*F_[...,0]>=0)&(Y-a*F_[...,1]<1664))*(1-a)+1e-4; wb=((X-(1-a)*G_[...,0]<1080)&(X-(1-a)*G_[...,0]>=0)&(Y-(1-a)*G_[...,1]<1664))*a+1e-4; m=(wb/(wa+wb)).astype(np.float32)[...,None]; f=(p*(1-m)+q*m).astype(np.uint8)
    f=f.astype(np.float32)   # sikistirma karelerini gokyuzunden sil
    m=((f.min(2)>150)&(np.mgrid[0:1664,0:1080][0]<520)).astype(np.float32); m=cv2.erode(m,np.ones((7,7))); m=cv2.GaussianBlur(m,(0,0),5); fk=cv2.resize(f,(270,416),interpolation=cv2.INTER_AREA); mk=cv2.resize(m,(270,416),interpolation=cv2.INTER_AREA)[...,None]; b=cv2.GaussianBlur(fk*mk,(0,0),7)/(cv2.GaussianBlur(mk,(0,0),7)[...,None]+1e-3); f=f*(1-m[...,None])+cv2.resize(b,(1080,1664),interpolation=cv2.INTER_CUBIC)*m[...,None]
    k=1920/1664; cx=.5+.10*(.5-t/d); w=1080/k; x0=min(max(cx*1080-w/2,0),1080-w); return gorunum(f,x0,0,w).astype(np.float32).clip(0,255)
_tar={}
def tarla(t,d):
    if not _tar:
        i=cv2.imread(D+'ls360k.png')[8:-8,8:-10].astype(np.float32); h,w=i.shape[:2]; u=520; T=np.zeros((h+u+300,w,3),np.float32); T[u:u+h]=i; a=cv2.GaussianBlur(np.vstack([i[:u][::-1],i[:200]]),(0,0),26)[:u]; T[:u]=a*np.linspace(.80,1,u)[:,None,None]
        for k in range(110): q=k/110; T[u+k]=T[u+k]*q+a[-1]*(1-q)
        al=i[-300:][::-1]; T[u+h:]=al; _tar['T']=T
    q=t/d; w=1210-95*q; return gorunum(_tar['T'],40+62*q,205+78*q,w).astype(np.float32).clip(0,255)
def traktor(t,d): return ls(t,4) if t<2 else tarla(t-2,2)
def zoom(f,z,cx,cy): return cv2.warpAffine(f,np.float32([[z,0,cx*W*(1-z)],[0,z,cy*H*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
_o={}
def silaj(t,d):
    import silaj as s
    if 's' not in _o: _o['s']=s.zemin()
    return zoom(s.ciz(t+.32,_o['s']),1+.07*t/d,.25,.3)
def izel(t,d):
    import izel as z
    if 'z' not in _o: _o['z']=(z.zemin(),z.kenar())
    return zoom(z.ciz(t+.12,*_o['z']),1+.05*t/d,.5,.42)
import pulluk as pl, digerleri as dg
S=[(38,43,drone(149,261),None,None),(43,48,lambda t,d:pl.ciz(t),'PULLUK',None),(48,52,lambda t,d:dg.mibzer(t),'MİBZER','ÖZTUNÇ'),(52,55,drone(1486,1539),'ROTOVATÖR',None),(55,59,lambda t,d:dg.gubre(t),'KATI GÜBRE<br>DAĞITMA',None),(59,63,silaj,'SİLAJ<br>MAKİNESİ',None),(63,67,traktor,'TRAKTÖR','LS TRACTOR'),(67,73,izel,'YEM KARMA','İZELMAK'),(73,79,lambda t,d:dg.romork(t),'RÖMORK','SER-SED')]
# ---- yazi katmanlari (1,5 kat net)
def katman():
    p=D+'yazi.npz'
    if os.path.exists(p): return np.load(p)
    from playwright.sync_api import sync_playwright
    BAR=''.join(f"@font-face{{font-family:Bar;font-weight:800;font-style:italic;src:url('file:///home/claude/yuksel-tarim-medya/motor/assets/font/barlow-condensed-{s}-800-italic.woff2');unicode-range:{u}}}" for s,u in (('latin-ext','U+0100-02AF,U+1E00-1EFF'),('latin','U+0000-00FF,U+0131,U+2019'))); O={}
    with sync_playwright() as q:
        b=q.chromium.launch(); pg=b.new_page(viewport={'width':720,'height':1280},device_scale_factor=1.5)
        for i,(_,_,_,u,m) in enumerate(S):
            for k,h in (('u',u),('m',m)):
                if not h: continue
                iki='<br>' in h; h=f"<div class=u style='top:{815 if iki else (826 if m else 880)}px;{'font-size:108px' if iki else ''}'>{h}</div>" if k=='u' else f"<div class=m style='top:962px'><b><i>{h}</i></b></div>"
                open('/tmp/t.html','w').write(f"<meta charset=utf8><style>{BAR}*{{margin:0}}body{{width:720px;height:1280px;background:transparent}}.u{{position:absolute;left:0;right:0;text-align:center;font:italic 800 122px/1.02 Bar;color:#fff;letter-spacing:-1px;text-shadow:0 6px 22px rgba(0,0,0,.6)}}.m{{position:absolute;left:0;right:0;text-align:center}}.m b{{display:inline-block;background:#ffcb2e;transform:skewX(-12deg);padding:0 28px 6px}}.m i{{display:block;transform:skewX(12deg);font:italic 800 62px/1.2 Bar;color:#12301c}}</style>{h}")
                pg.goto('file:///tmp/t.html'); pg.wait_for_timeout(350); pg.screenshot(path='/tmp/t.png',omit_background=True); a=cv2.imread('/tmp/t.png',-1).astype(np.float32); a[...,:3]*=a[...,3:]/255; a[...,3]/=255; O[f'{k}{i}']=a.astype(np.float16)
        b.close()
    np.savez_compressed(p,**O); return np.load(p)
KT={}
GR=np.clip((np.arange(H)-1117)/390,0,1).astype(np.float32)[:,None,None]; GR=GR*GR*(3-2*GR)*.90; YES=np.array([18,32,6],np.float32); VG=(1-.16*np.clip(((np.mgrid[0:H,0:W][1]/W-.5)**2+(np.mgrid[0:H,0:W][0]/H-.5)**2)*2,0,1)[...,None]).astype(np.float32)
def yazi(f,k,a,dy,s=1.):
    if a<=0: return f
    if k not in KT: KT[k]=_K[k].astype(np.float32)
    q=cv2.warpAffine(KT[k],np.float32([[s,0,W/2*(1-s)],[0,s,1400*(1-s)+dy]]),(W,H),flags=cv2.INTER_LINEAR); return f*(1-q[...,3:]*a)+q[...,:3]*a
def kare(n):
    """n: film karesi"""
    T=n/30; i=next(j for j,s in enumerate(S) if s[0]*30<=n<s[1]*30); s=S[i]; t=T-s[0]; d=s[1]-s[0]; f=s[2](t,d)
    if i: p=math.exp(-t*13); f=zoom(f,1+.055*p,.5,.42) if p>.02 else f; f=f+(255-f)*.34*math.exp(-t*24)
    if s[3]=='TRAKTÖR' and t>=2: q=t-2; p=math.exp(-q*13); f=zoom(f,1+.055*p,.5,.42) if p>.02 else f; f=f+(255-f)*.34*math.exp(-q*24)
    if s[3]:
        a=cik((t-.08)/.28); f=f*(1-GR*a)+YES*GR*a; f=yazi(f,f'u{i}',a,(1-a)*95,1+.16*(1-a))
        if s[4]: a=cik((t-.42)/.26); f=yazi(f,f'm{i}',a,(1-a)*60)
    return (f*VG).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    _K=katman()
    if sys.argv[1]=='deneme': L=[kare(int(round(float(x)*30))) for x in sys.argv[2:]]; cv2.imwrite('/tmp/k.jpg',np.hstack([cv2.resize(l,(405,720),interpolation=cv2.INTER_AREA) for l in L])); cv2.imwrite('/tmp/a.png',L[0])
    else:
        a,b,c=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','10','-preset','veryfast','-pix_fmt','yuv444p',c+'.tmp.mkv'],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(kare(n).tobytes())
        p.stdin.close(); r_=p.wait(); os.replace(c+'.tmp.mkv',c) if r_==0 else 0; print(c,r_)
