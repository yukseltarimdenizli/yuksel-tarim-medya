# boy cizgileri: murekkep maskesi + cizilme zamani haritasi + kalem ucu yolu
import numpy as np,cv2,json,math
from PIL import Image,ImageDraw,ImageFont
from scipy.spatial import cKDTree
from skimage.morphology import skeletonize
src=open('/home/claude/film/sb/yazan.py').read(); exec(src[src.index('def sirala'):src.index('for s,(x,y),fs in SAT')])
PM=9000; X0,Z0,Z1=-.07,.90,1.30; CW,CH=int(.14*PM),int((Z1-Z0)*PM); R=np.random.RandomState(7); fo=ImageFont.truetype('/home/claude/film/sb/cv-tam.ttf',int(.030*PM))
#        yas, z, egim, x sol/sag, cizgi (bas,bit), yazi (bas,bit)
IS=[(3,.945,-.045,-.046,.044,3,27,32,60),(4,1.016,.050,-.050,.043,73,80,81,91),(5,1.087,.008,-.049,.042,98,104,105,113),(6,1.157,-.03,-.047,.045,119,124,125,132),(7,1.228,.025,-.048,.044,137,141,142,149)]
M=np.zeros((CH,CW),np.float32); T=np.full((CH,CW),999.,np.float32); YOL=[]
px=lambda x:(x-X0)*PM; pz=lambda z:(Z1-z)*PM
def ekle(m,yol,t0,t1):
    st=np.r_[0,np.hypot(*np.diff(yol,axis=0).T)]; st=np.where(st>8,st*.4+10,st); z=np.cumsum(st); z=z/z[-1]; z=(z+.06*np.sin(z*math.pi*2)/(-math.pi*2)); t=t0+(t1-t0)*z; y,x=np.where(m>.02); d,i=cKDTree(yol).query(np.c_[x,y]); v=m[y,x]; g=v>M[y,x]; yy,xx,ii,vv=y[g],x[g],i[g],v[g]; M[yy,xx]=vv; T[yy,xx]=t[ii]; YOL.append((t,yol))
for yas,z,eg,xa,xb,a,b,c,d in IS:
    n=600; xs=np.linspace(xa,xb,n); w=np.cumsum(R.randn(n))*.00002; w-=np.linspace(w[0],w[-1],n); w+=.0004*np.sin(xs*140+yas); zs=z+eg*(xs-xa)-eg*.045+w; P=np.c_[px(xs),pz(zs)]; m=np.zeros((CH,CW),np.uint8)
    for i in range(n-1): cv2.line(m,(int(P[i,0]*16),int(P[i,1]*16)),(int(P[i+1,0]*16),int(P[i+1,1]*16)),255,int(7+2*math.sin(i*.021+yas)+R.randint(0,2)),cv2.LINE_AA,4)
    ekle(m.astype(np.float32)/255,P,a,b)
    # yazi harf harf
    s=f'{yas} yaş'; x=px(-.022+.003*(yas%3)); y=pz(z)-.0335*PM-eg*250; ys=[]; m=np.zeros((CH,CW),np.float32)
    for i,ch in enumerate(s):
        if ch==' ': continue
        im=Image.new('L',(CW,CH)); ImageDraw.Draw(im).text((x+fo.getlength(s[:i+1])-fo.getlength(ch),y),ch,font=fo,fill=255); q=np.asarray(im); ys.append(sirala(skeletonize(q>128))); m=np.maximum(m,q.astype(np.float32)/255)
    ekle(m,np.concatenate(ys),c,d)
# kursun kalem dokusu
g=cv2.GaussianBlur(R.rand(CH,CW).astype(np.float32),(0,0),sigmaX=.9,sigmaY=2.0); g=(g-g.mean())/g.std(); g2=cv2.GaussianBlur(cv2.resize(R.rand(CH//40,CW//6).astype(np.float32),(CW,CH),interpolation=cv2.INTER_CUBIC),(0,0),2); g2=(g2-g2.mean())/g2.std()
D=cv2.GaussianBlur(M,(0,0),1.6)*np.clip(  .80+.17*g+.10*g2,.30,1.0); cv2.imwrite('acilis/murekkep.png',(D*65535).clip(0,65535).astype(np.uint16))
# bos yerleri en yakin zamanla doldur
from scipy.ndimage import distance_transform_edt
_,ix=distance_transform_edt(T>900,return_indices=True); T=T[ix[0],ix[1]]; cv2.imwrite('acilis/zaman.png',(T/200*65535).astype(np.uint16))
# kalem yolu: kare -> (x,z,kalkma)
K=[]
for f in np.arange(-2,156,.25):
    for (t,P) in YOL:
        if t[0]<=f<=t[-1]: i=int(np.searchsorted(t,f).clip(0,len(t)-1)); K.append((f,P[i,0]/PM+X0,Z1-P[i,1]/PM,0.)); break
    else:
        on=[(t,P) for t,P in YOL if t[-1]<f]; ar=[(t,P) for t,P in YOL if t[0]>f]
        if not on: t,P=ar[0]; k=(t[0]-f)/5; K.append((f,P[0,0]/PM+X0-.004*k,Z1-P[0,1]/PM+.002*k,.004*min(1,k))); continue
        A=on[-1][1][-1]; ta=on[-1][0][-1]
        if not ar: k=min(1,(f-ta)/6); K.append((f,A[0]/PM+X0+.01*k,Z1-A[1]/PM+.004*k,.012*k)); continue
        t,B=ar[0][0][0],ar[0][1][0]; u=(f-ta)/(t-ta); u=u*u*(3-2*u); K.append((f,(A[0]+(B[0]-A[0])*u)/PM+X0,Z1-(A[1]+(B[1]-A[1])*u)/PM,(.010 if t-ta>4 else .004)*math.sin(math.pi*min(1,(f-ta)/(t-ta)))))
K=np.array(K); g=np.exp(-np.linspace(-2,2,5)**2); g/=g.sum()
for c in (1,2,3): K[:,c]=np.convolve(np.pad(K[:,c],2,'edge'),g,'valid')
json.dump({'yol':K.round(5).tolist(),'x0':X0,'z0':Z0,'z1':Z1},open('acilis/yol.json','w')); print(CW,CH,len(K))
v=np.dstack([D*(1-np.clip(T/150,0,1)),D,D*np.clip(T/150,0,1)]); cv2.imwrite('/tmp/yz3.jpg',cv2.resize((v*255).astype(np.uint8),None,fx=.3,fy=.3,interpolation=cv2.INTER_AREA))
