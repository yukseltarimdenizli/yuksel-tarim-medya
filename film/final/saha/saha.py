# 8. sahne: saha uzerinde yukselis + gokte 3B logo (33-38 sn, 150 kare), kapi sahnesinin kesintisiz devami
import cv2,numpy as np,math,sys,subprocess,os
sys.path.insert(0,'/home/claude/film/final/kapi'); import comp as kp
W,H=1080,1920; ss=kp.ss; L0='/home/claude/film/logo5/'
def logo(n,s,cy,a,f):
    p=L0+f'dn2/{n:04d}.png'; q=cv2.imread(p if os.path.exists(p) else L0+f'dn/{min(26,n):04d}.png',-1).astype(np.float32); q=q/257 if q.max()>255 else q; q[...,:3]*=q[...,3:]/255; h,w=q.shape[:2]; k=1060/w*s
    q=cv2.warpAffine(q,np.float32([[k,0,W/2-w*k/2],[0,k,cy-h*k*.47]]),(W,H),flags=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC).clip(0,255); al=q[...,3:]/255
    g=cv2.GaussianBlur(np.roll(al[...,0],14,0),(0,0),16)[...,None]*.42*a; f=f*(1-g)+np.array([60,30,5],np.float32)*g
    hl=cv2.GaussianBlur(al[...,0],(0,0),42)[...,None]*.20*a; f=f+(255-f)*hl*np.array([.75,.92,1],np.float32)*(1-al)
    return f*(1-al*a)+q[...,:3]*a
def ciz(n):
    t=n/30; f=kp.saha(kp.vz(33+t)).clip(0,255); k=n-48
    if k>=0: f=logo(min(100,k),.80+.03*ss(0,100,k),432,1,f)
    return f.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='deneme': cv2.imwrite('/tmp/k.jpg',np.hstack([cv2.resize(ciz(int(x)),(405,720),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]))
    else:
        a,b,c=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','10','-preset','veryfast','-pix_fmt','yuv444p',c],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(ciz(n).tobytes())
        p.stdin.close(); print(p.wait())
