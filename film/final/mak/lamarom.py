import cv2,numpy as np,torch
im=cv2.imread('/home/claude/film/ur/ta_18_temiz.png'); m=np.zeros(im.shape[:2],np.uint8)
K=[(146,134),(497,136),(698,137),(702,212),(708,215),(708,340),(703,378),(668,384),(668,432),(620,440),(600,480),(540,480),(505,470),(470,488),(428,480),(395,445),(190,445),(190,470),(168,470),(165,424),(50,418),(50,402),(95,398),(98,360),(140,325),(146,180)]
cv2.fillPoly(m,[np.int32(K)],255); m[:14,:70]=255; m[503:598,3:108]=255
net=torch.jit.load('/home/claude/film/lama/big-lama.pt',map_location='cpu').eval()
def g(a,m): 
    with torch.no_grad(): o=net(torch.from_numpy(a[...,::-1].copy()).permute(2,0,1)[None].float()/255,torch.from_numpy((m>0).astype(np.float32))[None,None])[0].permute(1,2,0).numpy()
    return (o[...,::-1]*255).clip(0,255).astype(np.uint8)
# once yarim boyda genel yapi, sonra tam boyda
s=g(cv2.resize(im,(400,304),interpolation=cv2.INTER_AREA),cv2.resize(m,(400,304),interpolation=cv2.INTER_NEAREST)); s=cv2.resize(s,(800,600),interpolation=cv2.INTER_CUBIC); cv2.imwrite('/tmp/a.png',np.hstack([s,g(im,m)]))
