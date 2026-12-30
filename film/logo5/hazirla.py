# orijinal logodan (pdf->svg) harfler + okun buyume adimlari -> sahne.json
import re,json,math,numpy as np
from shapely.geometry import Polygon,LineString,box
from shapely.ops import unary_union
S=open('../logo.svg').read(); G={}
def yol(d):
    tk=re.findall(r'[MLCHVZ]|-?\d+\.?\d*(?:e-?\d+)?',d); i=0; out=[]; cur=[]; c=''
    while i<len(tk):
        if tk[i].isalpha(): c=tk[i]; i+=1
        if c=='Z':
            if len(cur)>2: out.append(cur)
            cur=[]; continue
        if c=='M': p=(float(tk[i]),float(tk[i+1])); cur=[p]; i+=2; c='L'; continue
        if c=='L': p=(float(tk[i]),float(tk[i+1])); i+=2; cur.append(p)
        elif c=='H': p=(float(tk[i]),p[1]); i+=1; cur.append(p)
        elif c=='V': p=(p[0],float(tk[i])); i+=1; cur.append(p)
        elif c=='C':
            q=[(float(tk[i+k]),float(tk[i+k+1])) for k in (0,2,4)]; i+=6
            for t in np.linspace(0,1,9)[1:]: cur.append(tuple((1-t)**3*p[a]+3*(1-t)**2*t*q[0][a]+3*(1-t)*t*t*q[1][a]+t**3*q[2][a] for a in (0,1)))
            p=q[2]
    return out
def tem(P):
    o=[]
    for x,y in P:
        if not o or math.hypot(x-o[-1][0],y-o[-1][1])>.05: o.append((x,y))
    if math.hypot(o[0][0]-o[-1][0],o[0][1]-o[-1][1])<.05: o.pop()
    return o
for m in re.finditer(r'<g id="(glyph-[\d-]+)">\s*<path d="([^"]*)"',S): G[m[1]]=[tem(p) for p in yol(m[2])]
H=[]
for m in re.finditer(r'<use xlink:href="#(glyph-[\d-]+)" x="([\d.]+)" y="([\d.]+)"',S):
    x0,y0=float(m[2]),float(m[3])
    if G.get(m[1]): H.append({'sat':0 if y0<460 else 1,'P':[[(round(x+x0,3),round(-y-y0,3)) for x,y in p] for p in G[m[1]]]})
print(len(H),[ (h['sat'],len(h['P'])) for h in H])
L=json.load(open('../b/logo.json')); OK=Polygon(L[2][1]).buffer(0)
Y=[np.array(p,float) for p in ((196,-321),(295,-220),(327,-251),(421,-155))]; SG=[np.linalg.norm(b-a) for a,b in zip(Y,Y[1:])]; TOP=sum(SG); HW=14.6
yb=LineString([tuple(p) for p in Y]).buffer(HW+3,cap_style='flat',join_style='mitre'); bas=OK.intersection(Polygon([(395,-230),(500,-230),(500,-60),(330,-60),(330,-150),(385,-150)])).buffer(0)
bas=max(bas.geoms,key=lambda g:g.area) if bas.geom_type!='Polygon' else bas; print('bas',bas.bounds,OK.bounds)
from shapely.affinity import scale
kalan=OK.difference(yb).difference(bas.buffer(.5)); kalan=unary_union([g for g in (kalan.geoms if hasattr(kalan,'geoms') else [kalan]) if g.area>40]); print('kalan',kalan.bounds)
def yon(s):
    o=np.zeros(2)
    for d in np.linspace(-9,9,9):
        q=min(max(s+d,0),TOP-.01); a=0
        for l,A,B in zip(SG,Y,Y[1:]):
            if q<=a+l: o+=(B-A)/l; break
            a+=l
    return o/np.linalg.norm(o)
u1=(Y[3]-Y[2])/SG[2]; A1=math.atan2(u1[1],u1[0]); BP=np.array(bas.exterior.coords)-Y[3]
def adim(t):
    if t>=1: g=[OK]
    else:
        s=t*TOP; P=[Y[0]]; a=0
        for l,A,B in zip(SG,Y,Y[1:]):
            if s>=a+l: P.append(B)
            else: P.append(A+(B-A)*max(0,s-a)/l); break
            a+=l
        u=yon(s); al=math.atan2(u[1],u[0])-A1; c,q=math.cos(al),math.sin(al); e=P[-1]; hb=Polygon(BP@np.array([[c,q],[-q,c]])+e).buffer(0); g=[hb]
        if s>2: g.append(LineString([tuple(p) for p in P]).buffer(HW+3,cap_style='flat',join_style='mitre').intersection(OK.buffer(.05)))
        h=min(1,t*1.5); h=.12+.88*(1-(1-h)**2); g.append(scale(kalan.buffer(.4),h,h,origin=(211,-292)))
    U=unary_union(g).buffer(.35).buffer(-.35); Q=[U] if U.geom_type=='Polygon' else list(U.geoms); o=[]
    for p in Q:
        if p.area<8: continue
        for r in [p.exterior,*p.interiors]: o.append([(round(x,2),round(y,2)) for x,y in tem(list(r.simplify(.08).coords))])
    return o
N=34; OKS=[adim((k+1)/N) for k in range(N)]
json.dump({'yesil':[P for a,P in L if not a],'yaprak':[P for i,(a,P) in enumerate(L) if a and i!=2],'ok':OKS,'harf':H},open('sahne.json','w'))
from PIL import Image,ImageDraw
im=Image.new('RGB',(1500,900),'white'); d=ImageDraw.Draw(im)
for j,k in enumerate((3,8,13,18,24,33)):
    ox,oy=(j%3)*480,(j//3)*430
    for P in OKS[k]: d.polygon([((x-180)*1.35+ox,(-y-80)*1.5+oy) for x,y in P],fill=(210,150,30),outline='black')
im.save('/tmp/ok5.png')
