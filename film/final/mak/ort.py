# makine sahneleri ortak araclar (1080x1920)
import cv2,numpy as np,math,glob,os,sys
W,H=1080,1920; R=np.random.RandomState; kis=lambda x:max(0.,min(1.,x)); yum=lambda t:(lambda q:q*q*(3-2*q))(kis(t)); cik=lambda t:1-(1-kis(t))**3
D='/home/claude/film/final/mak/'; F='/home/claude/film/'
def _sp(k):
    o=[]
    for p in sorted(glob.glob(D+f'sp/{k}*.png')):
        q=cv2.imread(p,-1).astype(np.float32); q=q/257 if q.max()>256 else q; q[...,3]/=255; q[...,:3]*=q[...,3:]; o.append(q)
    return o
SP={k:_sp(k) for k in 'tk'}; MIP={}
def mip(k,i,b):
    """b: istenen boy (px); kaynak 176 px kare icinde cap ~150"""
    s=max(1,int(176/max(4,b*1.17)/1.0)); s=min(s,24); z=(k,i,s)
    if z not in MIP: q=SP[k][i]; MIP[z]=cv2.resize(q,(max(8,176//s),)*2,interpolation=cv2.INTER_AREA) if s>1 else q
    return MIP[z]
def koy(L,k,i,x,y,b,aci=0.,renk=(1,1,1),al=1.):
    """on carpimli RGBA katmana L (H,W,4) resim bas; L koordinati = ekran"""
    h,w=L.shape[:2]; r=int(b*.62)+2
    if x<-r or y<-r or x>w+r or y>h+r: return
    q=mip(k,i,b); n=q.shape[0]; s=b*1.17/n; c,d=math.cos(aci)*s,math.sin(aci)*s; x0,y0=int(x)-r,int(y)-r; m=2*r+1; M=np.float32([[c,-d,x-x0-(c-d)*(n-1)/2],[d,c,y-y0-(d+c)*(n-1)/2]])
    p=cv2.warpAffine(q,M,(m,m),flags=cv2.INTER_LINEAR)*al; a0,b0=max(0,-x0),max(0,-y0); a1,b1=min(m,w-x0),min(m,h-y0)
    if a1<=a0 or b1<=b0: return
    p=p[b0:b1,a0:a1]; T=L[y0+b0:y0+b1,x0+a0:x0+a1]; T*=1-p[...,3:]; T[...,:3]+=p[...,:3]*np.array(renk,np.float32); T[...,3:]+=p[...,3:]
def ust(f,L): return f*(1-L[...,3:])+L[...,:3]
def tozgur(s,t,w=W,h=H):
    """akan yumusak gurultu 0..1"""
    r=R(s); o=np.zeros((h//4,w//4),np.float32); g=0
    for k,(n,v) in enumerate(((5,10),(10,24),(22,52))): a=.6**k; b=r.rand(int(n*h/w)+60,n+6).astype(np.float32); z=(t*v*n/w) ; i=int(z); c=b[i%40:i%40+int(n*h/w)+3]; M=np.float32([[w/4/n,0,0],[0,w/4/n,-(z-i)*w/4/n]]); o+=a*cv2.warpAffine(c,M,(w//4,h//4),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); g+=a
    return o/g
def tozbas(f,m,renk=(158,194,220)): m=cv2.resize(m.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None].clip(0,.92); return f*(1-m)+np.array(renk,np.float32)*m
def gorunum(im,x0,y0,w,bord=cv2.BORDER_REFLECT): s=W/w; return cv2.warpAffine(im,np.float32([[s,0,-x0*s],[0,s,-y0*s]]),(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=bord)
