from PIL import Image,ImageDraw,ImageFont,ImageFilter
import glob,subprocess
U="/mnt/user-data/uploads/"; W,H=1080,1920
def fnt(w,s):
    p=[x for x in subprocess.run("fc-list | grep -i poppins | cut -d: -f1; find /home/claude/yuksel-tarim-medya -iname '*poppins*.ttf'",shell=True,capture_output=True,text=True).stdout.split('\n') if w.lower()+'.' in x.lower()]
    return ImageFont.truetype(p[0],s) if p else ImageFont.truetype('/home/claude/film/b/archivo.ttf',s)
B=lambda s:fnt('bold',s)
logo=Image.open('/home/claude/yuksel-tarim-medya/motor/assets/logo.png').convert('RGBA')
def kes(f,box):
    im=Image.open(U+f+'-image.jpg').convert('RGB').crop(box); r=max(W/im.width,H/im.height); im=im.resize((round(im.width*r),round(im.height*r)),3); x=(im.width-W)//2;y=(im.height-H)//2; return im.crop((x,y,x+W,y+H))
def golge(im,y0,y1,k=.8,ust=False):
    m=Image.new('L',(1,H)); [m.putpixel((0,y),int(255*k*min(1,max(0,((y-y0) if not ust else (y1-y))/(y1-y0))))) for y in range(H)]
    im.paste(Image.new('RGB',(W,H),(8,34,20)),mask=m.resize((W,H)))
def yaz(d,t,y,s,f=(255,255,255),st=0):
    F=B(s); w=d.textlength(t,font=F); d.text(((W-w)/2,y),t,font=F,fill=f,stroke_width=st,stroke_fill=(10,30,18)); return w
def hap(d,t,cx,y,s,bg,fg,px=34):
    F=B(s); w=d.textlength(t,font=F); d.rounded_rectangle((cx-w/2-px,y,cx+w/2+px,y+s*1.75),s*.87,fill=bg,outline=(255,255,255),width=4); d.text((cx-w/2,y+s*.12),t,font=F,fill=fg)
def serit(im):
    d=ImageDraw.Draw(im); d.rounded_rectangle((225,84,855,160),38,fill=(20,60,38),outline=(224,190,90),width=3); d.text((258,98),'YÜKSEL TARIM',font=B(32),fill='white'); d.text((540,104),'· DAYI SORUYOR #28',font=B(25),fill=(240,200,90)); return d
G=(255,206,60); K=[]
a=kes('69947a9a',(815,0,1630,1449)); golge(a,1150,1750); golge(a,300,800,.0) if False else golge(a,0,760,.95,True); d=serit(a); yaz(d,'Buyur Dayı,',215,64); yaz(d,'mibzer dediğin bu!',290,76,G); yaz(d,'ÖZTUNÇ',1370,150); yaz(d,'HUBUBAT MİBZERLERİ',1590,62,G); K.append(('1','Açılış','En iyi foto. Yavaşça yaklaşır, marka yazısı gelir.',a))
b=kes('73e3c7c1',(1010,120,1757,1449)); golge(b,1250,1800); golge(b,0,420,.6,True); d=serit(b); yaz(d,'SIRA SIRA',1440,110); yaz(d,'HAZIR STOKTA',1570,110,G); K.append(('2','Sıra sıra','Tekerler boyunca kayar, stok bolluğu görünür.',b))
c=kes('5ed1400b',(1270,0,2085,1449)); golge(c,1080,1600,.88); golge(c,0,420,.6,True); d=serit(c); yaz(d,'12’liden 22’liye',1235,92); 
for i,n in enumerate((12,14,16,18,20,22)): hap(d,f"{n}’{'li' if n==12 else 'lü' if n==14 else 'lı' if n==16 else 'li' if n in(18,) else 'li'}",230+(i%3)*310,1395+(i//3)*150,62,(250,246,234) if i!=5 else G,(20,70,40))
K.append(('3','Ölçüler','12’den 22’ye etiketler tek tek belirir.',c))
e=kes('e3fdb45f',(0,560,1134,2576)); golge(e,1080,1560,.92); golge(e,0,420,.5,True); d=serit(e); yaz(d,'YÜKSEL TARIM’DA',1215,96); hap(d,'5 yıl kredi',250,1370,46,(250,246,234),(20,70,40)); hap(d,'Takas',525,1370,46,(250,246,234),(20,70,40)); hap(d,'Karta taksit',815,1370,46,(250,246,234),(20,70,40)); yaz(d,'0543 509 19 01',1500,70,G); yaz(d,'0535 601 99 17',1590,70,G); yaz(d,'www.yukseltarimdenizli.com.tr',1700,46); K.append(('4','Çağrı','Satış koşulları, telefonlar, site.',e))
s=Image.new('RGB',(4*560+80,1290),(246,241,228)); d=ImageDraw.Draw(s); d.text((50,30),'#28 Mibzer mi, fırfır mı?  +  Öztunç eklentisi',font=B(52),fill=(20,70,40)); d.text((50,102),'Kaba taslak. Son halinde kareler hareketli olacak.',font=B(28),fill=(120,100,60))
for i,(n,t,ac,im) in enumerate(K):
    x=50+i*560; s.paste(im.resize((520,924),1),(x,165)); d.text((x,1100),f'{n}. {t}',font=B(38),fill=(20,70,40))
    y=1155; L='' 
    for w in ac.split():
        if d.textlength(L+' '+w,font=B(25))>510: d.text((x,y),L,font=B(25),fill=(70,70,60)); y+=36; L=w
        else: L=(L+' '+w).strip()
    d.text((x,y),L,font=B(25),fill=(70,70,60))
s.save('/mnt/user-data/outputs/Oztunc eklentisi taslak.jpg',quality=92)
