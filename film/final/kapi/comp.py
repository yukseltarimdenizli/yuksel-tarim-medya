# 7. sahne: kapi acilir, kamera kapidan gecip sahaya cikar (150 kare)
import cv2,numpy as np,math,sys,subprocess,os
W,H=1080,1920; ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(1,max(0,(x-a)/(b-a)))); kis=lambda x:min(1,max(0,x))
_v={}
def saha(ts):
    """drone videosu: optik akisla ara kare, 1080'e buyutme, hafif netlik. ts: videodaki saniye"""
    x=ts*30; x=round(x) if abs(x-round(x))<.03 else x; i=int(x); a=x-i
    def oku(n):
        if n not in _v:
            c=_v.setdefault('c',cv2.VideoCapture('/home/claude/film/yv/v.mp4'))
            if _v.get('p')!=n: c.set(cv2.CAP_PROP_POS_FRAMES,n)
            ok,f=c.read(); _v['p']=n+1; _v[n]=f
            for k in [k for k in _v if isinstance(k,int) and k<n-4]: del _v[k]
        return _v[n]
    A=oku(i)
    if a<.04: f=A
    else:
        B=oku(i+1); ga,gb=(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY) for q in (A,B)); d=_v.setdefault('dis',cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)); F=d.calc(ga,gb,None); G=d.calc(gb,ga,None); h,w=ga.shape; Y,X=np.mgrid[0:h,0:w].astype(np.float32)
        p=cv2.remap(A,X-a*F[...,0],Y-a*F[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); q=cv2.remap(B,X-(1-a)*G[...,0],Y-(1-a)*G[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); wa=((Y-a*F[...,1]<h)&(X-a*F[...,0]<w)&(X-a*F[...,0]>=0)&(Y-a*F[...,1]>=0))*(1-a)+1e-4; wb=((Y-(1-a)*G[...,1]<h)&(X-(1-a)*G[...,0]<w)&(X-(1-a)*G[...,0]>=0)&(Y-(1-a)*G[...,1]>=0))*a+1e-4; sm=cv2.GaussianBlur((wb/(wa+wb)).astype(np.float32),(0,0),1.5)[...,None]; f=(p*(1-sm)+q*sm).clip(0,255).astype(np.uint8)
    f=cv2.resize(f,(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32); b=cv2.GaussianBlur(f,(0,0),2.2); return f+(f-b)*.55
T0=14.05; HIZ=.845
def vz(sn):
    # film saniyesi -> video saniyesi: kapi aralanirken yavasca hizlanir, sonra gercek hizda (ara kare yok, goruntu net); temiz aralik 416-668
    f=round((sn-28)*30,3); u=min(1,max(0,(f-35)/24)); return (416+12*u*u+max(0,f-59))/30
def oda(f,kl):
    f=min(79,f); p=f'{kl}/{f:04d}.png'; b=cv2.imread(p,-1).astype(np.float32); b[...,:3]*=b[...,3:]/255; return b
def ciz(f,kl='t'):
    t=f/30; q=ss(44,140,f); q=q**1.08; b=oda(f,kl); h,w=b.shape[:2]; z=(1.0+.03*ss(0,60,f))*(1-q)+2.32*q; cx=.5*(1-ss(30,110,f))+.488*ss(30,110,f); cy=.5; k=W/w*z; sal=(1.6*math.sin(t*1.5)*(1-q),1.3*math.cos(t*1.2)*(1-q)); M=np.float32([[k,0,W/2-cx*w*k+sal[0]],[0,k,H/2-cy*h*k+sal[1]]]); r=cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,255); al=r[...,3:]/255
    X0,X1=(max(0,min(W,e*w*M[0,0]+M[0,2])) for e in (.215,.770)); Y0,Y1=(max(0,min(H,e*h*M[1,1]+M[1,2])) for e in (.20,.815)); sv=max(.80+.20*q,(Y1-Y0)/H,(X1-X0)/W); V=saha(vz(28+t)); D=(.492*w*M[0,0]+M[0,2],.47*h*M[1,1]+M[1,2]); ox=(D[0]-sv*W/2)*(1-q); oy=(D[1]-sv*H*.49)*(1-q); ox=min(max(ox,X1-sv*W),X0); oy=min(max(oy,Y1-sv*H),Y0); v=cv2.warpAffine(V,np.float32([[sv,0,ox],[0,sv,oy]]),(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).clip(0,255)
    par=ss(6,26,f)*(1-ss(40,104,f)); v=v*(1+.30*par)+np.array([150,195,225],np.float32)*.55*par; v=v.clip(0,255)
    dis=(1-al)*v; f_=r[...,:3]*(1-.10*ss(30,80,f))+dis
    # kapidan tasan isik
    g=cv2.resize(dis,(W//6,H//6),interpolation=cv2.INTER_AREA); g1=cv2.resize(cv2.GaussianBlur(g,(0,0),9),(W,H)); g2=cv2.resize(cv2.GaussianBlur(g,(0,0),34),(W,H)); ha=(g1*.32+g2*.50)*np.array([.78,.93,1.06],np.float32)*(.35+.65*par)*(1-ss(96,136,f)); f_=255-(255-f_.clip(0,255))*(1-ha.clip(0,255)/255*.8)
    return f_.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='deneme': cv2.imwrite('/tmp/k.jpg',np.hstack([cv2.resize(ciz(int(x),sys.argv[2]),(405,720),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]]))
    else:
        a,b,c=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','10','-preset','veryfast','-pix_fmt','yuv444p',c],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(ciz(n).tobytes())
        p.stdin.close(); print(p.wait())
