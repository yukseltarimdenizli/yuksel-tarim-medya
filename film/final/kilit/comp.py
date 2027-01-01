# 6. sahne: anahtar girer, doner, kapi araligindan altin isik sizar (120 kare)
import cv2,numpy as np,math,sys,subprocess
W,H=1080,1920; ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(1,max(0,(x-a)/(b-a))))
def hazir(ek):
    A=cv2.imread(f'A{ek}.png').astype(np.float32); L=cv2.imread(f'L{ek}.png').astype(np.float32); return A,L,cv2.GaussianBlur(L,(0,0),38*A.shape[1]/1440)
def key(f,w,h):
    b=cv2.imread(f'a/{min(80,f):04d}.png',-1).astype(np.float32); b[...,:3]*=b[...,3:]/255; return cv2.resize(b,(w,h),interpolation=cv2.INTER_CUBIC) if b.shape[1]!=w else b
def ciz(f,V):
    A,L,Lb=V; h,w=A.shape[:2]; o=w/1440; t=f/30; k=key(f,w,h).clip(0,255); al=k[...,3:]/255
    gir=ss(4,34,f); dx,dy=(150*(1-gir)+46)*o,(34*(1-gir)+20)*o; g=cv2.warpAffine(k[...,3],np.float32([[1,0,dx],[0,1,dy]]),(w,h)); g=cv2.GaussianBlur(g,(0,0),(13*(1-gir)+5)*o)[...,None]/255*.50
    isi=ss(66,100,f)*(1+.05*math.sin(t*9)); f_=A*1.30*(1-g*(1-.0))*(1-al)+k[...,:3]*1.25
    # kapi araligi isigi anahtarin arkasinda kalir
    sz=(L*1.0+Lb*1.5)*isi; f_=255-(255-f_.clip(0,255))*(1-np.clip(sz*(1-al*.75),0,255)/255)
    f_*=1-.10*(1-ss(0,8,f))
    q=ss(0,120,f); z=1.20+.16*q+.10*ss(84,120,f); cx=.44-.02*ss(70,120,f); cy=.50+.0*q; ww=w/z; hh=ww*16/9; sal=(.9*math.sin(t*1.7)*o,.7*math.cos(t*1.3)*o); x0=min(max(cx*w-ww/2+sal[0],0),w-ww); y0=min(max(cy*h-hh/2+sal[1],0),h-hh); m=W/ww
    r=cv2.warpAffine(f_.clip(0,255).astype(np.float32),np.float32([[m,0,-x0*m],[0,m,-y0*m]]),(W,H),flags=cv2.INTER_AREA if m<1 else cv2.INTER_CUBIC); ak=ss(108,120,f)*.55; return (r+ (255-r)*ak*np.array([.62,.82,1.0],np.float32)).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='deneme': V=hazir(sys.argv[2] if sys.argv[2]!='-' else ''); cv2.imwrite('/tmp/k.jpg',np.hstack([cv2.resize(ciz(int(x),V),(378,672),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]]))
    else:
        a,b,c=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; V=hazir(''); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','10','-preset','veryfast','-pix_fmt','yuv444p',c],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(ciz(n,V).tobytes())
        p.stdin.close(); print(p.wait())
