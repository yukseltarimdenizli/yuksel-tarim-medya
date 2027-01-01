# pulluk sahnesi hazirlik: temiz zemin + 5 pulluk katmani (x4 buyutulmus)
import sys,cv2,numpy as np; sys.path.insert(0,'/home/claude/film/sr'); import sr
im=cv2.imread('/home/claude/film/kare/saha.jpg'); ze=im.copy(); z=cv2.imread('/home/claude/film/b/zemin.jpg'); ze[330:1230,1130:2730]=z
s=open('/home/claude/film/b/kalk.py').read(); ns=dict(); exec(s[:s.index('x0,y0,w,hh=1130')].replace('import cv2,numpy as np,torch','import cv2,numpy as np'),ns); M=ns['M']
X0,X1,Y0,Y1=1380,2640,420,1290; m=sr.model(.4); K=3
def b(a): h,w=a.shape[:2]; return cv2.resize(sr.buyut(m,a),(w*K,h*K),interpolation=cv2.INTER_AREA).clip(0,255).astype(np.uint8)
cv2.imwrite('p_zemin.jpg',b(ze[Y0:Y1,X0:X1]),[1,96]); cv2.imwrite('p_on.png',b(im[Y0:Y1,X0:X1]))
for i,a in enumerate(M):
    q=a[Y0:Y1,X0:X1].astype(np.float32)/255; q=cv2.resize(q,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC); q=cv2.GaussianBlur(q,(0,0),2.2); q=np.clip((q-.42)/.30,0,1); cv2.imwrite(f'p_m{i}.png',(q*255).astype(np.uint8)); ys,xs=np.where(q>.5); print(i,xs.min(),xs.max(),ys.min(),ys.max())
