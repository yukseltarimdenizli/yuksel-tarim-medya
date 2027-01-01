from ort import *
MZ='/home/claude/yuksel-tarim-medya/dayi_ses/28ek/foto/'
# ---- 11 mibzer (48-52): gokten gercek bugday taneleri
_m=cv2.imread(MZ+'IMG_2076.jpg'); r=R(12)
TN=[]
for n,(k0,k1,ad,vz) in enumerate(((13,22,330,560),(24,40,150,860),(54,78,15,1500))):
    for _ in range(ad): b=r.uniform(k0,k1); TN.append((n,r.uniform(-40,W+40),r.uniform(0,H*1.25),b,vz*r.uniform(.88,1.12),r.normal(0,26)*(1+n*.5),r.randint(36),r.uniform(-5,5),r.uniform(.84,1.14),r.rand()*6.28))
TN.sort(key=lambda q:(q[0],q[3]))
def mibzer(t):
    q=yum(t/4)*.6+.4*t/4; w=870-70*q; x0=560+150*q; f=gorunum(_m,x0,(1449-w*16/9)*.5-40*(1-q) if w*16/9<1449 else -(w*16/9-1449)*.35,w).astype(np.float32)
    gir=min(1,t/.35)
    for n in (0,1,2):
        T=np.zeros((H,W,4),np.float32); AL=4 if n<2 else 5
        for s in range(AL):
            ts=t-s/AL/95; L=np.zeros((H,W,4),np.float32)
            for (m,x,y,b,v,vx,k,w_,ton,fz) in TN:
                if m!=n: continue
                yy=(y+v*(ts+.9)); tur=int(yy//(H*1.25)); yy=yy-(H*1.25)*tur-110
                if yy>v*ts+60 and ts<1.6 and tur==0 and (y+v*.9-110)>60: continue   # once bos gok, sonra yagmur
                a=fz+w_*ts; koy(L,'t',(k+int(abs(w_)*ts*1.6))%36 if 0 else k,x+vx*ts+6*math.sin(a),yy,b,a,(.72*ton,.93*ton,1.05*ton))
            T+=L/AL
        if n==2: T=cv2.GaussianBlur(T,(0,0),5.5)*.9
        # arkadaki taneler: makinenin ustune hafif golge
        if n==1: g=cv2.GaussianBlur(np.roll(T[...,3],(16,8),(0,1)),(0,0),5)[...,None]*.22; g[:560]=0; f*=1-g
        f=ust(f,T)
    return f
# ---- 13 kati gubre (55-59): bulutlar arkada yavas kayar, kamera yaklasir
_g=cv2.imread(F+'ur/gb10_1_4x.png')
def _gubhaz():
    p=D+'g_mask.png'; i=cv2.resize(_g,(1600,1200),interpolation=cv2.INTER_AREA)
    z=i[540:690,780:1060].astype(np.float32); zb=cv2.GaussianBlur(z,(0,0),1.2); r_=R(3)   # uretici telefon/web yazisi: levhanin duz rengiyle kapat
    for xa,xb in ((46,106),(126,202),(222,243)):
        for x in range(xa,xb):
            ya=int(31+(x-70)*.115+(3 if xa==126 else 0)); yb_=int(104+(x-55)*.115); u=np.linspace(0,1,yb_-ya)[:,None]; xs=slice(max(xa+1,x-3),min(xb-1,x+4)); c0,c1=zb[ya-2:ya+1,xs].mean((0,1)),zb[yb_:yb_+3,xs].mean((0,1)); z[ya:yb_,x]=c0*(1-u)+c1*u+r_.normal(0,1.1,(yb_-ya,1))
    i[540:690,780:1060]=z.clip(0,255).astype(np.uint8)
    if not os.path.exists(p):
        k=cv2.resize(i,(800,600),interpolation=cv2.INTER_AREA); m=np.full((600,800),cv2.GC_PR_BGD,np.uint8)
        fg=np.array([(20,205),(30,180),(70,200),(140,190),(150,160),(128,135),(345,-5),(420,-5),(770,200),(760,400),(800,420),(800,600),(0,600),(0,480),(95,470),(20,215)]); cv2.fillPoly(m,[fg],cv2.GC_PR_FGD)
        m[470:]=cv2.GC_FGD; m[:120,:110]=cv2.GC_BGD; m[:170,560:]=cv2.GC_BGD; m[:60,480:]=cv2.GC_BGD; cv2.fillPoly(m,[np.array([(360,10),(400,20),(730,190),(720,380),(300,430),(190,330),(170,160)])],cv2.GC_FGD)
        cv2.grabCut(k,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK); a=((m==1)|(m==3)).astype(np.uint8)*255; cv2.imwrite(p,a)
    return i,cv2.imread(p,0)
_GH=None
def gubre(t):
    global _GH
    if _GH is None:
        i,a=_gubhaz(); m=cv2.resize(a,(1600,1200),interpolation=cv2.INTER_LINEAR).astype(np.float32)/255; m=cv2.GaussianBlur(m,(0,0),1.6); m=np.clip((m-.45)/.4,0,1)
        ic=cv2.inpaint(cv2.resize(i,(400,300),interpolation=cv2.INTER_AREA),(cv2.dilate(cv2.resize(a,(400,300)),np.ones((7,7)))>40).astype(np.uint8)*255,5,cv2.INPAINT_TELEA); ic=cv2.GaussianBlur(cv2.resize(ic,(1600,1200),interpolation=cv2.INTER_CUBIC),(0,0),14); mm=cv2.GaussianBlur(cv2.dilate(a,np.ones((9,9))).astype(np.float32)/255,(0,0),4); mm=cv2.resize(mm,(1600,1200))[...,None]; gk=i*(1-mm)+ic*mm
        T=np.vstack([cv2.GaussianBlur(gk[:700][::-1],(0,0),10),gk[:900]]).astype(np.float32)   # ust: ayna, bulanik bulut
        _GH=(np.dstack([i.astype(np.float32)*m[...,None],m]),T)
    q_,T=_GH; q=yum(t/4)*.6+.4*t/4; gen=930-60*q; s=W/gen; x0=250+190*q; y0=8+6*q
    sg=s; f=cv2.warpAffine(T[700:],np.float32([[sg,0,-(x0*.80+60+34*t)*sg],[0,sg,-y0*sg]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    L=cv2.warpAffine(q_,np.float32([[s,0,-x0*s],[0,s,-y0*s]]),(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT); yb=int((1185-y0)*s); f=ust(f,L)
    if yb<H: o=f[yb-20:yb].mean((0,1),keepdims=True); f[yb:]=o
    return f
# ---- 17 tandem romork (73-79)
def romork(t):
    import tandem4 as td
    q=yum((t-.45)/4.1); im,pay=td.ciz(36*q); hh,ww=im.shape[:2]; p=yum((t-.2)/4.4); S=td.S; gw=(760+18*p)*S; x0=(28+34*p)*S; s=W/gw; yk=pay+475*S; e=(1.5*math.sin(t*1.7),1.2*math.sin(t*1.3)); zem=1175
    M=np.float32([[s,0,-x0*s+e[0]],[0,s,zem-yk*s+e[1]]]); f=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    yb=int((pay+596*S)*s+(zem-yk*s)); n=H-yb   # fotografin alti: ayni asfalt, aynalanmis kisa serit + duz doku
    if n>0:
        k=f[yb-int(95*s*S/1.42):yb]; k=k-cv2.GaussianBlur(k,(0,0),40); o=cv2.GaussianBlur(f[yb-60:yb].mean(0,keepdims=True),(0,0),150); T=np.vstack([k[::-1],k]*12)[:n]; f[yb:]=o+T.clip(-14,14); a=np.linspace(1,0,90)[:min(90,n),None,None]; f[yb:yb+len(a)]=f[yb:yb+len(a)]*(1-a)+f[yb-len(a):yb][::-1]*a
    return f
if __name__=='__main__':
    import time; fn=globals()[sys.argv[1]]; t=time.time(); L=[fn(float(x)).clip(0,255).astype(np.uint8) for x in sys.argv[2:]]; print((time.time()-t)/len(L)); cv2.imwrite('/tmp/k.jpg',np.hstack([cv2.resize(l,(540,960),interpolation=cv2.INTER_AREA) for l in L])); cv2.imwrite('/tmp/a.png',L[-1][150:1150])
