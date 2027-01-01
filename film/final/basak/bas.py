# 79-92 sn: kalem yazar, yazi filizlenir, basak buyur, altina doner. bas.py parca a b out | deneme <sn...>
import sys,cv2,numpy as np,math,os,subprocess
sys.path[:0]=['/home/claude/film/final/basak','/home/claude/film/sb']; import yaz1080 as yz
W,H=1080,1920; ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(1,max(0,(x-a)/(b-a)))); _s={}
def zoom(f,z,cx,cy): return cv2.warpAffine(f,np.float32([[z,0,cx*W*(1-z)],[0,z,cy*H*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def kare(n):
    """n: 0..389 (79. sn=0)"""
    t=n/30
    if t<7: return yz.ciz(t).astype(np.uint8)
    t-=7
    if 'z' not in _s: _s['z']=yz.ciz(8.0).astype(np.float32); _s['a']=yz.ciz(7.0).astype(np.float32)
    k=ss(0,1,t); f=_s['a'] if k<=0 else None
    f=yz.ciz(7+t).astype(np.float32) if t<1 else _s['z']
    zz=1.0+.13*ss(0,6.5,min(8,7+t))+.05*ss(3.5,7.5,min(8,7+t))
    m=min(112,int(t*30+.5)); q=cv2.imread(f'/home/claude/film/final/basak/b/{m:04d}.png',-1)
    if q is not None:
        q=q.astype(np.float32); q=q/257 if q.max()>256 else q; q[...,:3]*=q[...,3:]/255; s=W/q.shape[1]*zz; w,h=W/zz,H/zz; cx,cy=.5-.03*(zz-1)/.18,.5+.24*(zz-1)/.18; x0=min(max(cx*W-w/2,0),W-w); y0=min(max(cy*H-h/2,0),H-h); q=cv2.warpAffine(q,np.float32([[s,0,-x0*zz],[0,s,-y0*zz]]),(W,H),flags=cv2.INTER_CUBIC).clip(0,255); a=q[...,3:]/255; f=f*(1-a)+q[...,:3]
        if t>3.3:
            X=np.arange(W)[None,:]+np.arange(H)[:,None]*.5; g=np.exp(-((X-(150+(t-3.3)*1140))/80)**2)[...,None]; al=(a>.9)*np.clip((f[...,2:3]-f[...,0:1]-85)/60,0,1); f=f+g*al*85
    p=ss(0,6,t); return zoom(f.clip(0,255),1+.07*p,.5+.10*p,.5-.15*p).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='deneme': L=[kare(int(float(x)*30)) for x in sys.argv[2:]]; cv2.imwrite('/tmp/k.jpg',np.hstack([cv2.resize(l,(540,960),interpolation=cv2.INTER_AREA) for l in L])); cv2.imwrite('/tmp/a.png',L[0][900:1750])
    else:
        a,b,c=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','10','-preset','veryfast','-pix_fmt','yuv444p',c+'.tmp.mkv'],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(kare(n).tobytes())
        p.stdin.close(); r=p.wait(); os.replace(c+'.tmp.mkv',c) if r==0 else 0; print(c,r)
