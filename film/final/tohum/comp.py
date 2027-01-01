# 3. ve 4. sahne birlestirme: comp.py deneme|parca <a> <b> <cikti>
import cv2,numpy as np,json,math,sys,os,subprocess
W,H=1080,1920; ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(1,max(0,(x-a)/(b-a)))); J=json.load(open('uc.json')); UC=np.array(J['uc'])
Z=cv2.imread('zemin.png').astype(np.float32); FZ=cv2.imread('fzemin.png'); FZ=FZ.astype(np.float32) if FZ is not None else None
def al(p):
    b=cv2.imread(p,-1).astype(np.float32); b[...,:3]*=b[...,3:]/255; return b
def bitki(f):
    if f<33:
        a=f//8*8; b=min(a+8,32); 
        if a==b or f==a: return al(f'b/{a:04d}.png')
        return al(f'b/{a:04d}.png')*(1-(f-a)/8)+al(f'b/{b:04d}.png')*((f-a)/8)
    return al(f'b/{f:04d}.png')
def kirp(im,cx,cy,z,ek=cv2.INTER_LINEAR):
    h,w=im.shape[:2]; ww=w/z; hh=ww*H/W; x0=min(max(cx*w-ww/2,0),w-ww); y0=min(max(cy*h-hh/2,0),h-hh); k=W/ww; M=np.float32([[k,0,-x0*k],[0,k,-y0*k]]); return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if k<.999 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),M
yy=np.linspace(0,1,Z.shape[0])[:,None,None]; yz=J['yuzey'][1]; gok=np.clip((yz+.02-yy)/.03,0,1)*np.clip((Z.mean(2,keepdims=True)-95)/50,0,1); SIC=np.array([.80,.95,1.05],np.float32); g_=np.clip(yy/yz,0,1); Z=Z*(1-gok)+(Z*(1-.22*g_*(1-SIC)*4*.25)*np.array([.66,.80,.93]))*gok; Z=Z.astype(np.float32)
# taneyi saran sicak isik (hafif nefes alir)
Y_,X_=np.mgrid[0:H,0:W].astype(np.float32)
CYL=np.array([J['tohum'][1]-.02]*130)
def cekim3(f):
    t=f/30; q=ss(40,118,f); cy=(J['tohum'][1]-.015)*(1-q)+.375*q; z=1.95-.10*ss(0,45,f)*-1*.6-.42*q; z=1.95+.06*ss(0,45,f)-.45*q; cx=.5+.006*math.sin(t*.9)
    a,M=kirp(Z,cx,cy,z); b,_=kirp(bitki(f),cx,cy,z); al_=b[...,3:]/255; k=W/1080
    g=cv2.GaussianBlur(np.roll(np.roll(b[...,3],10,0),7,1),(0,0),9)[...,None]/255; sz=(J['yuzey'][1]*Z.shape[0]*M[1,1]+M[1,2]); alt=np.clip((Y_-sz+4)/10,0,1)[...,None]; a=a*(1-.55*g*alt)
    tx,ty=J['tohum'][0]*Z.shape[1]*M[0,0]+M[0,2],J['tohum'][1]*Z.shape[0]*M[1,1]+M[1,2]; r2=((X_-tx)**2+((Y_-ty)*1.1)**2)/(330*z/1.9)**2; isi=(.34+.10*math.sin(t*2.1))*np.exp(-r2*1.3)[...,None]*(1-.55*q); rn=np.array([.75,1.0,1.25],np.float32); f_=a*(1+isi*rn)*(1-al_)+b[...,:3]*np.array([.86,.93,.97],np.float32)*(1+.22*isi*rn)
    return f_.clip(0,255).astype(np.uint8)
def cekim4(f):
    t=f/30; q=ss(0,115,f); cy=.53-.075*q; z=1.34-.20*q; cx=.5+.01*q
    a,M=kirp(FZ,cx,cy,z); b,_=kirp(al(f'f/{f:04d}.png'),cx,cy,z); h,w=FZ.shape[:2]
    # gunes dogar: ufkun ardindan yukselen isik
    sx=(.80-.02*q)*w*M[0,0]+M[0,2]; sy=(.575-.125*ss(0,125,f))*h*M[1,1]+M[1,2]; uf=.55*h*M[1,1]+M[1,2]; d=np.hypot(X_-sx,Y_-sy); ufk=np.clip((uf+14-Y_)/46,0,1)[...,None]; par=np.array([.46,.78,1.0],np.float32)
    yk=np.clip((uf+20-Y_)/60,0,1)[...,None]; a=a*(1-yk*(1-(np.array([.60,.75,.90],np.float32)*(1-q)+np.array([.80,.92,1.0],np.float32)*q)))
    dis=(np.clip((66-d)/22,0,1)*240+np.exp(-(d/190)**2)*150)[...,None]*ufk*par; hale=(np.exp(-(d/520)**1.3)*120*(.45+.55*q))[...,None]*par
    a=255-(255-a)*(1-np.clip(dis,0,255)/255); al_=b[...,3:]/255; kn=b[...,:3]*(1+.12*q); f_=a*(1-al_)+kn; f_=255-(255-f_)*(1-np.clip(hale,0,255)/255*.62); gr=np.array([.97,.99,1.02]); return (f_*(.92+.10*q)*gr).clip(0,255).astype(np.uint8)
cek=lambda n:cekim3(n) if n<120 else cekim4(n-120)
if __name__=='__main__':
    if sys.argv[1]=='deneme':
        L=[cv2.resize(cek(int(x)),(405,720),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]; cv2.imwrite('/tmp/t.jpg',np.hstack(L))
    else:
        a,b,c=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','10','-preset','veryfast','-pix_fmt','yuv444p',c],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(cek(n).tobytes())
        p.stdin.close(); print(p.wait())
