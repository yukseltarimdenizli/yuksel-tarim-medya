import cv2,numpy as np,os,sys,subprocess,math
Z=np.load('dunya.npz'); Cw,Mw,f,kare=Z['C'],Z['M'],float(Z['f']),Z['kare']; TUM=sorted(os.listdir('ham')); W,H=1280,720
def pw(i,P): q=Mw[i]@(np.array(P,float)-Cw[i]); return f*q[0]/q[2]+640,f*q[1]/q[2]+360,f/q[2]
rs=np.random.RandomState(3); PF=[(rs.normal(.2,.6),rs.normal(-.3,.5),9+50*rs.rand()**1.6,rs.uniform(1.0,2.6),rs.uniform(.35,1.1),rs.normal(.15,.35),rs.randint(0,8)) for _ in range(110)]
def puf(s):
    n=128; Y,X=np.mgrid[-1:1:n*1j,-1:1:n*1j]; g=np.zeros((n,n),np.float32); a=1
    for k in range(5): g+=a*cv2.resize(np.random.RandomState(s*9+k).rand(3*2**k+1,3*2**k+1).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC); a*=.6
    g=(g-g.min())/(g.max()-g.min()); return np.clip((1-np.sqrt(X*X+Y*Y))*1.5,0,1)**1.4*np.clip(g*1.7-.35,0,1)
PT=[puf(s) for s in range(8)]
def kareyap(i):
    z=cv2.imread('ham/'+TUM[kare[i]]).astype(np.float32); r=cv2.resize(cv2.imread(f'r/{i:04d}.png',-1).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC).clip(0,255); a=r[...,3:]/255; o=z*(1-a)+r[...,:3]*a; y=np.clip(r[...,:3].min(2,keepdims=True)-120,0,120)*a*np.array([.6,.85,1.],np.float32); o+=cv2.GaussianBlur(y,(0,0),5)*.7+cv2.GaussianBlur(y,(0,0),22)*.8
    T=np.zeros((H,W),np.float32)
    for x,y,t0,om,b,vx,s in PF:
        t=(i-t0)/30
        if t<0 or t>om: continue
        u=t/om; px,py,ol=pw(i,(5.35+x+vx*t*2,18.2+y,.15+b*t*.8)); R=int(ol*(.45+1.5*u**.6)*(.7+b*.5)); 
        if R<3: continue
        p=cv2.resize(PT[s],(2*R,2*R))*(min(1,t*7)*(1-u)**1.3*.42); x0,y0=int(px-R),int(py-R); X0,Y0=max(0,x0),max(0,y0); X1,Y1=min(W,x0+2*R),min(H,y0+2*R)
        if X1>X0 and Y1>Y0: T[Y0:Y1,X0:X1]=1-(1-T[Y0:Y1,X0:X1])*(1-p[Y0-y0:Y1-y0,X0-x0:X1-x0])
    T=T[...,None]; o=o*(1-T)+np.array([172,193,212],np.float32)*T
    g=max(0,1-abs(i-26)/24)*2.2 if i>10 else 0; dx,dy=g*math.sin(i*2.3),g*math.cos(i*3.1); S=1.008; o=cv2.warpAffine(o,np.float32([[S,0,dx-W*(S-1)/2],[0,S,dy-H*(S-1)/2]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    return o.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if len(sys.argv)>1:
        for i in map(int,sys.argv[1:]): cv2.imwrite(f'k{i}.jpg',kareyap(i))
    else:
        n=len(kare); p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 19 -pix_fmt yuv420p -movflags +faststart ok-deneme.mp4',shell=True,stdin=subprocess.PIPE)
        for i in range(n): p.stdin.write(kareyap(i).tobytes())
        p.stdin.close(); p.wait()
