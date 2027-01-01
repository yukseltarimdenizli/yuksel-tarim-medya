# Real-ESRGAN (kucuk genel model) ile temiz buyutme. d: gurultu temizleme 0..1 (dusuk = dokuyu korur)
import torch,torch.nn as nn,torch.nn.functional as Fn,cv2,numpy as np,sys,time
class A(nn.Module):
    def __init__(s,nf=64,nc=32,up=4):
        super().__init__(); s.up=up; b=[nn.Conv2d(3,nf,3,1,1),nn.PReLU(nf)]
        for _ in range(nc): b+=[nn.Conv2d(nf,nf,3,1,1),nn.PReLU(nf)]
        b+=[nn.Conv2d(nf,3*up*up,3,1,1)]; s.body=nn.ModuleList(b); s.us=nn.PixelShuffle(up)
    def forward(s,x):
        o=x
        for l in s.body: o=l(o)
        return s.us(o)+Fn.interpolate(x,scale_factor=s.up,mode='nearest')
K='/home/claude/film/sr/'
def model(d=.5):
    g,w=(torch.load(K+f,map_location='cpu',weights_only=True) for f in ('g.pth','w.pth')); g,w=(q.get('params',q) for q in (g,w)); m=A(); m.load_state_dict({k:d*g[k]+(1-d)*w[k] for k in g}); return m.eval()
@torch.inference_mode()
def buyut(m,im,ol=None,parca=256):
    h,w=im.shape[:2]; o=np.zeros((h*4,w*4,3),np.float32); pad=16
    for y in range(0,h,parca):
        for x in range(0,w,parca):
            y0,x0=max(0,y-pad),max(0,x-pad); y1,x1=min(h,y+parca+pad),min(w,x+parca+pad); t=torch.from_numpy(im[y0:y1,x0:x1,::-1].copy()).permute(2,0,1)[None].float()/255; r=m(t)[0].permute(1,2,0).clamp(0,1).numpy()[...,::-1]; ye,xe=min(h,y+parca),min(w,x+parca); o[y*4:ye*4,x*4:xe*4]=r[(y-y0)*4:(ye-y0)*4,(x-x0)*4:(xe-x0)*4]
    o=(o*255); return o if ol is None else cv2.resize(o,ol,interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    m=model(float(sys.argv[3]) if len(sys.argv)>3 else .5); t=time.time(); im=cv2.imread(sys.argv[1]); cv2.imwrite(sys.argv[2],buyut(m,im)); print(round(time.time()-t,1))
