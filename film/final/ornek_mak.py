import sys,subprocess,cv2,numpy as np
sys.path[:0]=['silaj','izel']; import silaj as si,izel as iz
W,H=1080,1920; Y=np.arange(H)[:,None,None]; g=np.clip((Y-1120)/420,0,1).astype(np.float32); g=g*g*(3-2*g)*.93; KY=np.array([30,44,18],np.float32)
VG=(1-.20*np.clip(((np.mgrid[0:H,0:W][1]/W-.5)**2+(np.mgrid[0:H,0:W][0]/H-.5)**2)*2,0,1)[...,None]).astype(np.float32)
def zoom(f,z,cx,cy): return cv2.warpAffine(f,np.float32([[z,0,cx*W*(1-z)],[0,z,cy*H*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
a=si.zemin(); b=iz.zemin(); m=iz.kenar()
for n in range(120): f=zoom(si.ciz(.1+n/30,a),1+.07*n/120,.25,.3); p.stdin.write(((f*(1-g)+KY*g)*VG).clip(0,255).astype(np.uint8).tobytes())
for n in range(150): f=zoom(iz.ciz(.1+n/30,b,m),1+.05*n/150,.5,.42); p.stdin.write(((f*(1-g)+KY*g)*VG).clip(0,255).astype(np.uint8).tobytes())
p.stdin.close(); print(p.wait())
