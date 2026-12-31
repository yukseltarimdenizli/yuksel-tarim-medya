from PIL import Image,ImageFilter,ImageEnhance,ImageDraw
import numpy as np,cv2
W,H=720,1280; F='/home/claude/film/'
def ust(bg,png,ad,toz=[]):
    b=Image.open(bg).convert('RGB').resize((W,H),3); p=Image.open(png).convert('RGBA').resize((W,H),3); b.paste(p,(0,0),p)
    a=np.asarray(b).astype(float); r=np.random.RandomState(3)
    for x,y,R,g in toz:
        n=cv2.GaussianBlur(r.rand(H//4,W//4),(0,0),6); n=(n-n.min())/(n.max()-n.min()); n=cv2.resize(n,(W,H)); Y,X=np.mgrid[0:H,0:W]; m=np.clip(1-np.hypot((X-x)/R,(Y-y)/(R*.5)),0,1)**1.3*np.clip(n*1.8-.4,0,1)*g; a=a*(1-m[...,None])+np.array([214,196,170])*m[...,None]
    Image.fromarray(a.clip(0,255).astype(np.uint8)).save(ad,quality=94)
ust(F+'yv/015.jpg','hazir.png','c_hazir.jpg',[(360,1150,460,.55),(360,860,330,.4)])
ust(F+'yv/018.jpg','ok.png','c_ok.jpg',[(120,790,240,.7),(260,800,220,.35)])
def uzat(f,ad,y0,ekle=None,kapat=None,gen=720,kx=0):
    im=cv2.imread(f)
    if kapat: 
        x,y,w,h=kapat; m=np.zeros(im.shape[:2],np.uint8); m[y:y+h,x:x+w]=255; im=cv2.inpaint(im,m,5,cv2.INPAINT_TELEA); im[y:y+h,x:x+w]=np.clip(im[y:y+h,x:x+w].astype(float)+np.random.RandomState(1).normal(0,7,(h,w,1)),0,255)
    s=gen/im.shape[1]; im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); im=im[:,kx:kx+W]; h=im.shape[0]
    T=np.zeros((H,W,3),np.uint8); T[y0:y0+h]=im; 
    u=im[:24].mean(0); u=np.repeat(u[60:-60].mean(0)[None],W,0)
    for y in range(y0): k=1-(y0-y)/y0; T[y]=np.clip(u*(.62+.38*k)*np.array([1.06-.06*k,1,1]),0,255)
    d=min(60,y0); im=im.copy()
    for i in range(90): a=i/90; T[y0+i]=(T[y0+i]*a+T[y0-1]*(1-a)).astype(np.uint8)
    alt=im[::-1]; k=H-y0-h
    if k>0:
        c=cv2.GaussianBlur(im[-40:].astype(np.float32),(0,0),40).mean(0,keepdims=True); c=cv2.GaussianBlur(c,(0,0),90); r=np.random.RandomState(2); n=sum(cv2.resize(r.normal(0,1,(max(2,k//q),W//q)).astype(np.float32),(W,k),interpolation=cv2.INTER_CUBIC)*w for q,w in ((1,5),(3,5),(9,4),(40,5))); g=np.linspace(1,.6,k)[:,None,None]; T[y0+h:]=np.clip((c+n[...,None])*g,0,255)
        for i in range(70): q=i/70; e=y0+h-70+i; T[e]=np.clip(T[e]*(1-q**2)+(c[0]+r.normal(0,8,(W,1)))*q**2,0,255) 
    o=Image.fromarray(T[...,::-1])
    if ekle: p,(px,py,pw)=ekle; g=Image.open(p).convert('RGBA'); g=g.resize((pw,int(g.height*pw/g.width)),3); o.paste(g,(px,py),g)
    o.save(ad,quality=94)
uzat(F+'ur/iz8t_1.jpg','c_iz.jpg',560,None,(0,500,115,100))
uzat(F+'ur/ss1_1.jpg','c_ss.jpg',430,None,(0,500,115,99),860,60)

o=Image.open('c_iz.jpg'); g=Image.open('girdap.png').transpose(Image.FLIP_TOP_BOTTOM); g=g.crop(g.getbbox()); g=g.resize((640,int(g.height*640/g.width)),3); o.paste(g,(345-320,715-g.height),g); o.save('c_iz2.jpg',quality=94)
uzat(F+'ur/gb10_1.jpg','c_gubre.jpg',285,None,(0,505,112,95),800,36)

uzat('silaj_k.png','c_silaj.jpg',1,None,None,720,0)
