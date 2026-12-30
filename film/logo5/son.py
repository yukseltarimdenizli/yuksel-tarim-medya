# isik huzmesi, toz, altin tozu, parlama, renk. python son.py <kare klasoru> <kamera.json> <cikti.mp4> | ... kare numaralari -> jpg
import cv2,numpy as np,json,sys,os,subprocess,math
KL,KJ,CK=sys.argv[1:4]; SEC=[int(x) for x in sys.argv[4:]]; C=json.load(open(KJ)); im=cv2.imread(f'{KL}/0000.jpg'); H,W=im.shape[:2]; o=W/1080
rs=np.random.RandomState(4)
def puf(s):
    n=192; Y,X=np.mgrid[-1:1:n*1j,-1:1:n*1j]; g=np.zeros((n,n),np.float32); a=1
    for k in range(6): g+=a*cv2.resize(np.random.RandomState(s*9+k).rand(3*2**k+1,3*2**k+1).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC); a*=.6
    g=(g-g.min())/(g.max()-g.min()); return (np.clip((1-np.sqrt(X*X+Y*Y))*1.4,0,1)**1.5*np.clip(g*1.7-.4,0,1)).astype(np.float32)
PT=[puf(s) for s in range(8)]
PF=[(rs.uniform(-2.1,2.1),2+22*rs.rand()**1.4,rs.uniform(1.1,2.6),rs.uniform(.5,1.2),rs.normal(0,.3),rs.randint(8)) for _ in range(80)]+[(-2.5+5*j/11+rs.normal(0,.1),63+j*1.9+rs.uniform(0,3),rs.uniform(.7,1.2),rs.uniform(.25,.45),rs.normal(0,.2),rs.randint(8)) for j in range(11) for _ in (0,1)]
SP=[(rs.uniform(.06,.94),rs.uniform(.25,.80),rs.uniform(44,125),rs.uniform(1.0,2.6),rs.uniform(.03,.10),rs.uniform(1.1,3.2),rs.uniform(0,6),rs.uniform(-.02,.02)) for _ in range(110)]
YY,XX=np.mgrid[0:H,0:W].astype(np.float32); VG=1-.30*np.clip(((XX/W-.5)**2*1.1+(YY/H-.47)**2*1.5)*1.9,0,1)[...,None]
def yer(f,x):
    g=C[f]['g']; t=(x+2.5)/2.5; a,b=(g[0],g[1]) if t<1 else (g[1],g[2]); t=t if t<1 else t-1; return (a[0]+(b[0]-a[0])*t)*W,(1-(a[1]+(b[1]-a[1])*t))*H
def yap(f):
    z=cv2.imread(f'{KL}/{f:04d}.jpg').astype(np.float32); c=C[f]; bir=(c['g1'][1]-c['g'][1][1])*H
    # huzme
    sx,sy=c['gunes'][0]*W,(1-c['gunes'][1])*H; k=4; s=cv2.resize(z,(W//k,H//k),interpolation=cv2.INTER_AREA); L=np.clip((s.min(2)-150)/105,0,1); D=np.exp(-(((XX[::k,::k][:H//k,:W//k]-sx)/(.42*W))**2+((YY[::k,::k][:H//k,:W//k]-sy)/(.42*W))**2)); m=L*D; a=m.copy(); r=m.copy()
    for q in range(1,6):
        S=1+.055*2**(q-1)*.55; M=np.float32([[S,0,sx/k*(1-S)],[0,S,sy/k*(1-S)]]); r=(r+cv2.warpAffine(r,M,(W//k,H//k)))/2
    r=cv2.resize(cv2.GaussianBlur(r,(0,0),2.2),(W,H),interpolation=cv2.INTER_CUBIC)[...,None]; z=255-(255-z)*(1-np.clip(r,0,1)*.42*np.array([.45,.75,1.],np.float32))
    # toz
    T=np.zeros((H,W),np.float32)
    for x,t0,om,b,vx,p in PF:
        t=(f-t0)/30
        if t<=0 or t>=om: continue
        u=t/om; px,py=yer(f,x+vx*t*2); py-=bir*(.12+b*t*.45); R=int(bir*(.35+1.25*u**.6)*(.6+b*.5)); q=cv2.resize(PT[p],(2*R,2*R))*(min(1,t*8)*(1-u)**1.4*.26); x0,y0=int(px-R),int(py-R); X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+2*R),min(H,y0+2*R)
        if X1>X0 and Y1>Y0: T[Y0:Y1,X0:X1]=1-(1-T[Y0:Y1,X0:X1])*(1-q[Y0-y0:Y1-y0,X0-x0:X1-x0])
    T=T[...,None]; z=z*(1-T)+np.array([112,146,182],np.float32)*T
    # altin tozu
    E=np.zeros((H,W),np.float32)
    for x,y,t0,om,v,rr,fz,vx in SP:
        t=(f-t0)/30
        if t<=0 or t>=om: continue
        a=math.sin(math.pi*t/om)*(.55+.45*math.sin(fz+t*9)); cv2.circle(E,(int((x+vx*t+.008*math.sin(fz+t*3))*W*16),int((y-v*t)*H*16)),int(rr*o*16),float(a),-1,cv2.LINE_AA,4)
    E=E+cv2.GaussianBlur(E,(0,0),4*o)*2.2; E=E[...,None]; z=z+E*np.array([70,165,255],np.float32)*.8
    # parlama + renk
    b=np.clip(z-205,0,60); z=z+cv2.GaussianBlur(b,(0,0),9*o)*.35+cv2.GaussianBlur(b,(0,0),34*o)*.4
    n=np.clip(z/255,0,1); n=n+.13*(n*n*(3-2*n)-n)*2; l=n.mean(2,keepdims=True); n=l+(n-l)*1.12; n=n*np.array([.965,1.,1.03],np.float32)*VG
    g=1.7*max(0,1-abs(f-9)/14)*o if f>2 else 0
    if g: n=cv2.warpAffine(n,np.float32([[1.006,0,g*math.sin(f*2.3)-.003*W],[0,1.006,g*math.cos(f*3.1)-.003*H]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    return (n.clip(0,1)*255+rs.uniform(-.5,.5,(H,W,1))).clip(0,255).astype(np.uint8)
if SEC:
    for f in SEC: cv2.imwrite(f'{CK}_{f:04d}.jpg',yap(f),[1,94])
else:
    N=len([x for x in os.listdir(KL) if x[:4].isdigit()]); g=CK[:-4]+'.gecici.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-movflags','+faststart',g],stdin=subprocess.PIPE)
    for f in range(N): p.stdin.write(yap(f).tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename(g,CK); print(N)
