import cv2,numpy as np,torch
im=cv2.imread('/home/claude/film/kare/saha.jpg'); H,W=im.shape[:2]; h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); ox,oy=900,560
mv=cv2.inRange(h,(98,95,35),(128,255,255)); 
P1=[(545,275),(700,275),(760,560),(620,560),(545,370)]; P2=[(745,290),(960,290),(1000,480),(990,560),(870,560),(780,440),(745,395)]
P3=[(970,285),(1150,285),(1156,425),(1225,449),(1275,455),(1275,560),(1125,560),(1020,490),(980,440),(965,380)]
P4=[(1155,280),(1345,250),(1350,338),(1370,350),(1372,386),(1432,398),(1465,414),(1465,500),(1340,500),(1290,452),(1225,447),(1157,425)]
P5=[(1345,250),(1440,250),(1680,360),(1680,475),(1540,470),(1470,440),(1465,412),(1432,396),(1372,384),(1370,350),(1350,338)]
T={0:None,1:(883,403,26),2:(1133,402,26),3:(1344,368,24),4:(1518,341,24)}; M=[]
for i,p in enumerate((P1,P2,P3,P4,P5)):
    b=np.zeros((H,W),np.uint8); cv2.fillPoly(b,[np.array(p)+(ox,oy)],255); a=cv2.bitwise_and(mv,b)
    if T[i]: x,y,r=T[i]; cv2.circle(a,(x+ox,y+oy),r,255,-1); 
    a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(a); 
    for k in range(1,n):
        if s[k][4]<160: a[l==k]=0
    M.append(cv2.GaussianBlur(a,(0,0),.9))
x0,y0,w,hh=1130,330,1600,900
top=np.max(M,0); dl=cv2.dilate((top>20).astype(np.uint8)*255,np.ones((15,15)))
c=im[y0:y0+hh,x0:x0+w]; m=dl[y0:y0+hh,x0:x0+w]; H2,W2=(hh+7)//8*8,(w+7)//8*8
cp=cv2.copyMakeBorder(c,0,H2-hh,0,W2-w,cv2.BORDER_REFLECT); mp=cv2.copyMakeBorder(m,0,H2-hh,0,W2-w,cv2.BORDER_REFLECT)
net=torch.jit.load('/home/claude/film/lama/big-lama.pt',map_location='cpu').eval()
with torch.no_grad(): o=net(torch.from_numpy(cp[...,::-1].copy()).permute(2,0,1)[None].float()/255,torch.from_numpy((mp>0).astype(np.float32))[None,None])[0].permute(1,2,0).numpy()
ze=(o[...,::-1]*255).clip(0,255)[:hh,:w].astype(np.float32); cv2.imwrite('/home/claude/film/b/zemin.jpg',ze)
rs=np.random.RandomState(4); son=ze.copy(); kal=[60,130,205,285,365]
Y,X=np.mgrid[:hh,:w].astype(np.float32)
def gur(s,t): 
    g=np.zeros((hh,w),np.float32); a=1
    for k in range(5): g+=a*cv2.resize(np.random.RandomState(t+k).rand(int(4*2**k*hh/w)+2,4*2**k+2).astype(np.float32),(w,hh),interpolation=cv2.INTER_CUBIC); a*=.55
    return (g-g.min())/(g.max()-g.min())
# golge: yerde kendi izi, yukseldikce yumusar
gol=np.zeros((hh,w),np.float32)
for a,k in zip(M,kal):
    q=a[y0:y0+hh,x0:x0+w].astype(np.float32)/255; ys=np.where(q.max(1)>.3)[0]; alt=ys.max(); A=np.float32([[1,0,6],[0,.55,alt*.45-6]]); q=cv2.warpAffine(q,A,(w,hh)); gol=np.maximum(gol,cv2.GaussianBlur(q,(0,0),7+k*.05)*(.8-k*.0009))
son*=(1-gol*.62)[...,None]
def koy(img,al,dx,dy):
    global son
    A=np.float32([[1,0,dx],[0,1,dy]]); f=cv2.warpAffine(img,A,(w,hh),borderMode=cv2.BORDER_REPLICATE); q=cv2.warpAffine(al,A,(w,hh))[...,None]; son=son*(1-q)+f*q
toz=np.zeros((hh,w),np.float32)
sira=[4,3,2,1,0]
for i in sira:
    a=M[i][y0:y0+hh,x0:x0+w].astype(np.float32)/255; xs=np.where(a.max(0)>.3)[0]; ys=np.where(a.max(1)>.3)[0]; k=kal[i]; alt=ys.max(); cx=(xs.min()+xs.max())/2; en=xs.max()-xs.min()
    # dokulen toprak
    for n in range(300):
        u=rs.rand(); x=xs.min()+en*rs.rand(); ta=[np.where(a[:,min(w-1,int(x))]>.3)[0]]; y1=(ta[0].max() if len(ta[0]) else alt)-k; y=y1+(k+ (alt-(ta[0].max() if len(ta[0]) else alt))*0+6)*(u**1.35); r=rs.choice([1,1,1,2,2,3,4]); ton=rs.uniform(.35,.85); renk=np.array([84,112,140])*ton
        uz=int(r+u*7); cv2.ellipse(son,(int(x+rs.normal(0,3)),int(y)),(max(1,r),max(1,r+uz//3)),0,0,360,renk.tolist(),-1,cv2.LINE_AA)
    toz+=np.exp(-((X-cx)/(en*.55))**2-((Y-(alt-8))/(26+k*.05))**2)*.85+np.exp(-((X-cx)/(en*.33))**2-((Y-(alt-k*.5))/(k*.42+12))**2)*.3
    koy(c.astype(np.float32),a,0,-k)
t=np.clip(toz*(.25+1.0*gur(6,11)),0,.8)[...,None]; son=son*(1-t)+np.array([176,205,226],np.float32)*t
for i in sira: a=M[i][y0:y0+hh,x0:x0+w].astype(np.float32)/255; koy(c.astype(np.float32),a*.75,0,-kal[i])
cv2.imwrite('/home/claude/film/y_kalk.jpg',son.clip(0,255),[1,94])
