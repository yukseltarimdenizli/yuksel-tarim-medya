# 113-120 sn: logo + slogan + telefon
import sys; sys.path.insert(0,'/home/claude/film/final/mak'); from ort import *
import subprocess
LV='/mnt/user-data/outputs/Yuksel Tarim logo filmi.mp4'
def katman():
    from playwright.sync_api import sync_playwright
    BAR=''.join(f"@font-face{{font-family:Bar;font-weight:800;font-style:italic;src:url('file:///home/claude/yuksel-tarim-medya/motor/assets/font/barlow-condensed-{s}-800-italic.woff2');unicode-range:{u}}}" for s,u in (('latin-ext','U+0100-02AF,U+1E00-1EFF'),('latin','U+0000-00FF,U+0131,U+2019'))); O=[]
    with sync_playwright() as q:
        b=q.chromium.launch(); pg=b.new_page(viewport={'width':720,'height':1280},device_scale_factor=1.5)
        for h in ("<div style=\"top:128px;font:italic 800 84px/1 Bar;color:#fff;letter-spacing:0\">Emek veren <span style='color:#ffcb2e'>yükselir.</span></div>","<div style=\"top:1010px;font:italic 800 62px/1.1 Bar;color:#ffcb2e\">0543 509 19 01 · 0535 601 99 17</div><div style=\"top:1086px;font:600 31px/1.2 Poppins;color:#fff\">www.yukseltarimdenizli.com.tr</div>"):
            open('/tmp/t3.html','w').write(f"<meta charset=utf8><style>{BAR}*{{margin:0}}body{{width:720px;height:1280px;background:transparent}}div{{position:absolute;left:0;right:0;text-align:center;text-shadow:0 4px 18px rgba(0,0,0,.75),0 2px 4px rgba(0,0,0,.6)}}</style>{h}")
            pg.goto('file:///tmp/t3.html'); pg.wait_for_timeout(400); pg.screenshot(path='/tmp/t3.png',omit_background=True); a=cv2.imread('/tmp/t3.png',-1).astype(np.float32); a[...,:3]*=a[...,3:]/255; a[...,3]/=255; O.append(a)
        b.close()
    return O
K=katman(); c=cv2.VideoCapture(LV); F=[]
while 1:
    ok,f=c.read()
    if not ok: break
    F.append(f)
r=R(4); TZ=[(r.rand(),r.rand(),r.uniform(1.2,3.6),r.uniform(.3,.9),r.uniform(-.008,.008),r.uniform(-.02,-.006),r.rand()*6.28) for _ in range(46)]
def kare(n):
    t=n/30; f=F[min(len(F)-1,n)].astype(np.float32)
    if n>120:   # donuk kalmasin: isikta yukselen tozlar
        m=np.zeros((H//2,W//2),np.float32); g=min(1,(n-120)/30)
        for x,y,b,a,vx,vy,p in TZ: cv2.circle(m,(int((x+vx*t+.008*math.sin(t+p))%1*W/2*16),int(((.1+.62*y)+vy*t)*H/2*16)),int(b*16),float(a*(.5+.5*math.sin(t*2.2+p))),-1,cv2.LINE_AA,4)
        f=f+cv2.resize(cv2.GaussianBlur(m,(0,0),1.2),(W,H))[...,None]*np.array([90,170,225],np.float32)*.75*g
    z=1+.045*yum(t/7)*.4+.045*.6*t/7; f=cv2.warpAffine(f.clip(0,255),np.float32([[z,0,W*.5*(1-z)],[0,z,H*.45*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC)
    for i,b in ((0,3.95),(1,4.6)):
        a=cik((t-b)/.45)
        if a>0: q=cv2.warpAffine(K[i],np.float32([[1,0,0],[0,1,(1-a)*(-40 if i==0 else 50)]]),(W,H)); f=f*(1-q[...,3:]*a)+q[...,:3]*a
    return f.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='deneme': cv2.imwrite('/tmp/k.jpg',np.hstack([cv2.resize(kare(int(x)),(486,864),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]))
    else:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','10','-preset','veryfast','-pix_fmt','yuv444p',sys.argv[1]],stdin=subprocess.PIPE)
        for n in range(211): p.stdin.write(kare(n).tobytes())
        p.stdin.close(); print(p.wait())
