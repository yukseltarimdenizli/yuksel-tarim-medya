import base64,glob
from PIL import Image
from playwright.sync_api import sync_playwright
Image.open('/mnt/user-data/uploads/69947a9a-image.jpg').convert('RGB').crop((815,0,1630,1449)).resize((1080,1920),3).save('bg.jpg',quality=93)
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
F=''
for ad,k,w,st in (('Anton','anton',400,'normal'),('Alfa','alfa-slab-one',400,'normal'),('Kau','kaushan-script',400,'normal'),('Bar','barlow-condensed',800,'italic'),('BarN','barlow-condensed',700,'normal')):
    for s,u in (('latin-ext','U+0100-02AF,U+1E00-1EFF'),('latin','U+0000-00FF,U+0131,U+2019')):
        F+=f"@font-face{{font-family:{ad};src:url(data:font/woff2;base64,{b(f'node_modules/@fontsource/{k}/files/{k}-{s}-{w}-{st}.woff2')});unicode-range:{u}}}"
bas='<svg width="{w}" viewBox="0 0 120 40" style="{st}"><g fill="{c}"><path d="M0 19h70v2H0z"/>'+''.join(f'<ellipse cx="{74+i*8}" cy="13" rx="7" ry="3.6" transform="rotate(-28 {74+i*8} 13)"/><ellipse cx="{74+i*8}" cy="27" rx="7" ry="3.6" transform="rotate(28 {74+i*8} 27)"/>' for i in range(5))+'<ellipse cx="113" cy="20" rx="7" ry="3.4"/></g></svg>'
B=lambda w,c,st='':bas.replace('{w}',str(w)).replace('{c}',c).replace('{st}',st)
def derin(n,c): return ','.join(f'0 {i}px 0 {c}' for i in range(1,n+1))
S={
'A':f'''<div style="position:absolute;top:1235px;width:1080px;text-align:center;transform:rotate(-4deg)">
 <div style="position:relative;font:270px/1.18 Anton;letter-spacing:6px"><span style="position:absolute;left:0;right:0;color:#7a4a06;text-shadow:{derin(13,'#5b3503')},0 26px 34px rgba(0,0,0,.65)">ÖZTUNÇ</span><span style="position:relative;background:linear-gradient(180deg,#fff6cf 18%,#ffd451 48%,#f0a516 62%,#ffdf7a 88%);-webkit-background-clip:text;color:transparent">ÖZTUNÇ</span></div>
 <div style="font:104px/1.2 Kau;color:#fff;margin-top:44px;text-shadow:0 5px 0 #0c3a21,0 10px 22px rgba(0,0,0,.7)">Hububat Mibzerleri</div></div>''',
'B':f'''<div style="position:absolute;top:1235px;width:1080px;text-align:center">
 <div style="font:184px/1.3 Alfa;color:#fff7e2;letter-spacing:2px;text-shadow:{derin(9,'#c98a14')},0 22px 30px rgba(0,0,0,.6)">ÖZTUNÇ</div>
 <div style="display:flex;align-items:center;justify-content:center;gap:22px;margin-top:22px">{B(190,'#ffcf45')}<span style="font:700 40px BarN;color:#ffcf45">●</span>{B(190,'#ffcf45','transform:scaleX(-1)')}</div>
 <div style="font:92px/1.25 BarN;color:#ffcf45;letter-spacing:7px;margin-top:8px;text-shadow:0 5px 16px rgba(0,0,0,.7)">HUBUBAT MİBZERLERİ</div></div>''',
'C':f'''<div style="position:absolute;top:1215px;left:70px">
 <div style="font:290px/1.08 Bar;color:#fff;letter-spacing:-3px;text-shadow:0 14px 34px rgba(0,0,0,.65)">ÖZTUNÇ</div>
 <div style="display:inline-block;background:#ffcb2e;transform:skewX(-12deg);padding:6px 40px 12px;margin:18px 0 0 14px;box-shadow:14px 14px 0 rgba(12,70,38,.95)"><span style="display:block;transform:skewX(12deg);font:96px/1.15 Bar;color:#0f4527">HUBUBAT MİBZERLERİ</span></div></div>'''}
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':1080,'height':1920})
    for k,h in S.items():
        pg.set_content(f'''<style>{F}*{{margin:0;box-sizing:border-box}}</style><body style="width:1080px;height:1920px;background:url(data:image/jpeg;base64,{b('bg.jpg')});overflow:hidden"><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,32,18,.72),transparent 22%,transparent 52%,rgba(6,32,18,.9) 80%,rgba(6,32,18,.96))"></div>{h}</body>'''); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400); pg.screenshot(path=f'{k}.png')
from PIL import ImageDraw,ImageFont
s=Image.new('RGB',(3*640+80,1290),(246,241,228)); d=ImageDraw.Draw(s); f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',54)
for i,k in enumerate('ABC'): s.paste(Image.open(f'{k}.png').convert('RGB').resize((600,1067),1),(50+i*640,120)); d.text((50+i*640+250,25),f'{i+1}',font=ImageFont.truetype(f.path,66),fill=(20,70,40))
s=s.crop((0,0,s.width,1230)); s.save('/mnt/user-data/outputs/Oztunc yazi secenekleri.jpg',quality=93)
