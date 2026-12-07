"""Yüksel Tarım — ürün vitrinli hareketli video (1080x1920, 30 fps).
Sahneler: logo açılışı → başlık → ürün kahraman sahnesi (kesilmiş ürün) → çerçeveli fotoğraf
sahneleri (sinematik kamera hareketi) → kapanış. İçerik video.json'dan gelir.
Kullanım: python3 motion2.py <video.json> <cikti.mp4>   |  önizleme: ... <out_dir> 10,50,90
"""
import base64, json, sys, pathlib, subprocess, shutil, tempfile, html, mimetypes
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).parent
FPS, W, H = 30, 1080, 1920
WEB = "www.yukseltarimdenizli.com.tr"

def uri(p):
    p = ROOT / p; mt = mimetypes.guess_type(str(p))[0] or "image/png"
    return f"data:{mt};base64," + base64.b64encode(p.read_bytes()).decode()

CSS = r"""
*{margin:0;padding:0;box-sizing:border-box}
:root{--g:#2F5737;--gd:#14281A;--au:#D4A445;--cr:#F5F0E3}
body{width:1080px;height:1920px;overflow:hidden;font-family:Poppins,sans-serif;background:var(--gd);position:relative;color:#fff}
.sc{position:absolute;inset:0;overflow:hidden;visibility:hidden}
.abs{position:absolute} canvas{position:absolute;inset:0}
.halo{left:50%;width:640px;height:640px;margin-left:-320px;border-radius:50%;background:radial-gradient(circle,#F5F0E3 0 58%,rgba(245,240,227,.35) 59%,rgba(245,240,227,0) 70%)}
.lg{position:absolute;left:50%;top:700px;width:440px;height:380px;margin-left:-220px}
.lg img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain}
.glint{position:absolute;inset:0;background:linear-gradient(105deg,transparent 40%,rgba(255,255,255,.8) 50%,transparent 60%);background-size:200% 100%;mix-blend-mode:overlay}
.brand{left:0;right:0;text-align:center;font-weight:700;font-size:82px;letter-spacing:6px;white-space:nowrap}
.brand i{display:inline-block;font-style:normal}
.city{left:0;right:0;text-align:center;color:var(--au);font-size:34px;font-weight:500}
.hdr{left:64px;top:76px;display:flex;align-items:center;gap:20px}
.hdr img{width:86px} .hdr b{display:block;font-size:32px;letter-spacing:1px} .hdr span{font-size:19px;letter-spacing:6px;color:var(--au);font-weight:500}
.kick{padding:14px 30px;background:var(--au);color:var(--gd);font-weight:700;font-size:30px;border-radius:50px;transform-origin:left center;letter-spacing:1px}
.title{font-weight:700;line-height:1.06}
.wd{display:inline-block;overflow:hidden;vertical-align:bottom;padding:0 .2em .08em 0}
.wd i{display:inline-block;font-style:normal} .wd.gold i{color:var(--au)}
.brush{position:absolute;height:22px;background:var(--au);border-radius:12px;transform-origin:left}
.spot{inset:0;background:radial-gradient(ellipse 70% 45% at 50% 62%,rgba(212,164,69,.28),rgba(20,40,26,0) 70%)}
.ghost{left:-40px;right:-40px;text-align:center;font-weight:700;font-size:560px;line-height:1;color:transparent;-webkit-text-stroke:3px rgba(212,164,69,.22);letter-spacing:-10px}
.label{left:64px;font-size:34px;font-weight:600;color:var(--au);letter-spacing:8px}
.pname{left:64px;right:64px;font-size:150px;font-weight:700;line-height:1;letter-spacing:-2px}
.pdesc{left:64px;right:64px;font-size:40px;font-weight:500;line-height:1.3;color:rgba(255,255,255,.88)}
.chips{left:64px;right:64px;display:flex;flex-wrap:wrap;gap:18px}
.chip{padding:16px 30px;border-radius:60px;border:3px solid var(--au);background:rgba(20,40,26,.65);font-size:36px;font-weight:600;white-space:nowrap}
.chip b{color:var(--au)}
.hero{left:50%}
.hero img{width:100%;display:block;filter:drop-shadow(0 30px 40px rgba(0,0,0,.45))}
.floor{left:50%;width:900px;height:90px;margin-left:-450px;border-radius:50%;background:radial-gradient(ellipse,rgba(0,0,0,.55),rgba(0,0,0,0) 70%)}
.bgblur{inset:-80px;background-size:cover;background-position:center;filter:blur(34px) brightness(.42) saturate(1.2)}
.frame{left:48px;right:48px;border-radius:30px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.55);outline:4px solid rgba(212,164,69,.9);outline-offset:-4px}
.frame .ph{position:absolute;inset:0;background-size:cover;background-position:center;filter:contrast(1.08) saturate(1.15) brightness(1.03)}
.frame:after{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at center,rgba(0,0,0,0) 55%,rgba(0,0,0,.45));pointer-events:none}
.inset{width:430px;border-radius:22px;overflow:hidden;border:5px solid var(--au);box-shadow:0 20px 50px rgba(0,0,0,.6)}
.inset img{width:100%;display:block}
.inset .cap{position:absolute;left:0;right:0;bottom:0;padding:10px 16px;background:linear-gradient(transparent,rgba(0,0,0,.8));font-size:24px;font-weight:600}
.wipe{position:absolute;top:-400px;bottom:-400px;width:900px;background:var(--au);transform:skewX(-18deg);z-index:50}
.wipe2{position:absolute;top:-400px;bottom:-400px;width:500px;background:var(--g);transform:skewX(-18deg);z-index:49}
.price{left:64px;display:flex;align-items:baseline;gap:14px;padding:14px 30px 16px;border-radius:24px;background:var(--au);color:var(--gd);box-shadow:0 18px 40px rgba(0,0,0,.45);transform-origin:left center}
.price small{font-size:26px;font-weight:600;letter-spacing:1px;position:absolute;top:-44px;left:6px;color:var(--au)}
.price b{font-size:104px;line-height:1;font-weight:700;font-variant-numeric:tabular-nums;letter-spacing:-2px}
.price span{font-size:46px;font-weight:700}
.gcol{left:70px;right:70px;top:640px;display:flex;flex-direction:column;align-items:center;gap:34px}
.gtitle{text-align:center;font-weight:700;line-height:1.08;color:#fff}
.gtitle .wd.gold i{color:var(--au)}
.gsub{padding:0 20px;text-align:center;font-size:42px;line-height:1.45;color:rgba(255,255,255,.9)}
.gline{height:6px;width:420px;background:var(--au);border-radius:6px;transform-origin:center}
.gkick{text-align:center;font-size:32px;font-weight:600;letter-spacing:10px;color:var(--au)}
.glogo{left:50%;width:150px;margin-left:-75px}
.ltitle{font-size:84px;font-weight:700;line-height:1.08;color:var(--g)}
.litem{display:flex;align-items:center;gap:28px;background:#fff;border-radius:28px;padding:26px 30px;box-shadow:0 14px 36px rgba(26,51,33,.14)}
.litem b{flex:none;width:84px;height:84px;border-radius:50%;background:var(--g);color:var(--au);display:grid;place-items:center;font-size:44px;font-weight:700}
.litem span{font-size:40px;font-weight:600;line-height:1.25;color:var(--gd)}
.perks{left:64px;right:64px;display:flex;flex-wrap:wrap;gap:14px}
.perk{display:flex;align-items:center;gap:10px;padding:12px 22px;border-radius:16px;background:var(--cr);color:var(--gd);font-size:30px;font-weight:700;white-space:nowrap;box-shadow:0 10px 24px rgba(0,0,0,.35)}
.perk i{font-style:normal;color:var(--g);font-size:30px}
.web{left:0;right:0;text-align:center;font-size:42px;font-weight:600}
.cta{left:50%;padding:24px 54px;border-radius:70px;background:var(--au);color:var(--gd);font-size:40px;font-weight:700;white-space:nowrap}
.ring{border:4px solid var(--au);border-radius:80px}
.qava{left:50%;width:300px;height:300px;margin-left:-150px;border-radius:50%;background-size:cover;border:8px solid var(--au);box-shadow:0 20px 50px rgba(26,51,33,.3)}
.qfoto{left:50%;border-radius:28px;overflow:hidden;border:6px solid var(--au);box-shadow:0 24px 54px rgba(26,51,33,.3)}
.qfoto img{display:block;width:100%;height:100%;object-fit:cover}
.qstars{left:0;right:0;text-align:center;font-size:64px;letter-spacing:10px;color:var(--au)}
.qstars i{display:inline-block;font-style:normal}
.qmark{left:64px;font-size:260px;line-height:1;font-weight:700;color:var(--au);opacity:.9}
.qtext{left:90px;right:90px;font-size:46px;line-height:1.42;font-weight:500;color:var(--gd);font-style:italic}
.qtext span{display:inline}
.qname{left:64px;right:64px;text-align:center;font-size:52px;font-weight:700;color:var(--g)}
.qloc{left:64px;right:64px;text-align:center;font-size:34px;font-weight:600;color:#8a6a24}
.cami{left:0;right:0;transform-origin:50% 100%}
.cami svg{display:block;width:100%;height:auto}
.hilal{width:150px;height:150px}
.ay{width:260px;height:260px;border-radius:50%;box-shadow:-46px 24px 0 0 #F5D58A;filter:drop-shadow(0 0 30px rgba(245,213,138,.55))}
.fmfoto{background-size:cover;background-position:center}
.endhalo{left:50%;width:460px;height:460px;margin-left:-230px;border-radius:50%;background:var(--cr);box-shadow:0 0 0 18px rgba(212,164,69,.35)}
"""

JS = r"""
const FPS=30, $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
function spring(f,{damping=12,stiffness=120,mass=1}={}){ if(f<=0) return 0; let x=0,v=0; const dt=1/FPS/4;
  for(let i=0;i<f*4;i++){const a=(-stiffness*(x-1)-damping*v)/mass; v+=a*dt; x+=v*dt;} return x;}
function lerp(f,[a,b],[c,d],e=t=>t){ const t=Math.min(1,Math.max(0,(f-a)/(b-a))); return c+(d-c)*e(t);}
const eio=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2, eo=t=>1-Math.pow(1-t,3);
const S=(el,o)=>{ if(el) for(const k in o) el.style[k]=o[k]; };
function field(cv,f,color,alpha){ const c=cv.getContext('2d'); c.clearRect(0,0,1080,1920); c.strokeStyle=color; c.lineWidth=3; const vx=540,vy=-300;
  c.globalAlpha=alpha; for(let i=-14;i<=14;i++){c.beginPath();c.moveTo(vx,vy);c.lineTo(540+i*170,1920);c.stroke();}
  c.lineWidth=2; for(let k=0;k<14;k++){const z=((k+f/45)%14)/14,y=vy+(1920-vy)*z*z; c.globalAlpha=alpha*z; c.beginPath();c.moveTo(0,y);c.lineTo(1080,y);c.stroke();} c.globalAlpha=1;}
const P=[...Array(70)].map((_,i)=>({x:(i*397)%1080,y:(i*733)%1920,s:2+(i%5),v:.4+(i%7)/6}));
function dust(cv,f,col){ const c=cv.getContext('2d'); c.fillStyle=col; for(const p of P){const y=(p.y-f*p.v*3+7680)%1920,x=p.x+Math.sin((f+p.y)/40)*18;
  c.globalAlpha=.25+.35*Math.abs(Math.sin((f+p.x)/30)); c.beginPath(); c.arc(x,y,p.s,0,7); c.fill();} c.globalAlpha=1;}
function words(root,t0){ $$('.wd i',root).forEach((el,i)=>{const s=spring(t0-i*4,{damping:13,stiffness:140}); S(el,{transform:`translateY(${(1-s)*115}%) rotate(${(1-s)*8}deg)`});}); }
function pops(root,sel,t0,gap=5){ $$(sel,root).forEach((el,i)=>{const s=spring(t0-i*gap,{damping:9,stiffness:150}); S(el,{transform:`scale(${s})`,opacity:Math.min(1,s*2)});}); }

const SCENES=__SCENES__;
const R={
 intro(el,t,d){ field($('canvas',el),t,'#D4A445',.10); dust($('canvas',el),t,'#D4A445');
   const out=lerp(t,[d-14,d],[0,1],eio), ls=spring(t-4,{damping:11,stiffness:90});
   S($('.halo',el),{transform:`translateY(${-out*300}px) scale(${spring(t,{damping:14,stiffness:70})*(1-out*.5)})`,opacity:1-out});
   S($('.lg',el),{opacity:1-out,transform:`translateY(${-out*300}px) scale(${(.55+.45*ls)*(1-out*.5)})`,filter:`blur(${Math.max(0,(1-ls)*12)}px)`});
   const r=lerp(t,[14,42],[0,210],eo); S($('.la',el),{clipPath:`polygon(0 100%,0 ${100-r}%,${r}% 100%)`});
   S($('.glint',el),{backgroundPosition:`${lerp(t,[42,66],[-600,600])}px 0`});
   $$('.brand i',el).forEach((c,i)=>{const s=spring(t-28-i*2.2,{damping:14,stiffness:160}); S(c,{transform:`translateY(${(1-s)*90}px)`,opacity:Math.min(1,s*1.4)});});
   S($('.brand',el),{opacity:1-out}); S($('.city',el),{opacity:lerp(t,[46,60],[0,1])*(1-out),letterSpacing:`${lerp(t,[46,72],[4,20],eo)}px`}); },
 headline(el,t,d){ field($('canvas',el),t+80,'#2F5737',.06);
   const up=lerp(t,[0,22],[0,1],eio); S(el,{clipPath:`polygon(0 ${100-up*100+(1-up)*9}%,100% ${100-up*100}%,100% 100%,0 100%)`});
   S($('.hdr',el),{transform:`translateX(${(1-spring(t,{damping:16}))*-500}px)`});
   S($('.kick',el),{transform:`scale(${spring(t-6,{damping:9,stiffness:150})})`}); words(el,t-12);
   const gw=$('.wd.gold',el), n=$$('.wd',el).length; if(gw){const r=gw.getBoundingClientRect(),b=lerp(t,[14+n*4,26+n*4],[0,1],eo);
     S($('.brush',el),{left:r.left+'px',top:(r.bottom-26)+'px',width:(r.width*.9)+'px',transform:`scaleX(${b}) skewX(-12deg)`});}
   S($('.wm',el),{transform:`rotate(${-10+t*.08}deg)`}); },
 hero(el,t,d){ field($('canvas',el),t,'#D4A445',.07); dust($('canvas',el),t,'#D4A445');
   S($('.ghost',el),{transform:`translateX(${lerp(t,[0,d],[120,-120])}px)`,opacity:lerp(t,[0,16],[0,1])});
   S($('.hdr',el),{opacity:lerp(t,[4,16],[0,1])});
   S($('.label',el),{opacity:lerp(t,[8,20],[0,1]),letterSpacing:`${lerp(t,[8,30],[2,8],eo)}px`});
   const n=spring(t-12,{damping:14,stiffness:120}); S($('.pname',el),{transform:`translateY(${(1-n)*120}px)`,opacity:Math.min(1,n*1.5),clipPath:`inset(0 0 ${(1-n)*100}% 0)`});
   const dr=spring(t-18,{damping:15,stiffness:70}), push=lerp(t,[30,d],[1,1.06]);
   S($('.hero',el),{transform:`translateX(calc(-50% + ${(1-dr)*1300}px)) scale(${push}) rotate(${(1-dr)*-2}deg)`});
   S($('.floor',el),{opacity:dr,transform:`scaleX(${.6+.4*dr})`});
   S($('.pdesc',el),{opacity:lerp(t,[40,54],[0,1]),transform:`translateY(${lerp(t,[40,56],[30,0],eo)}px)`});
   pops(el,'.chip',t-50,6); S($('.foot',el),{transform:`translateY(${(1-spring(t-20,{damping:16}))*160}px)`}); },
 photo(el,t,d){ const kb=lerp(t,[0,d],[0,1]), cfg=SCENES[el.dataset.i];
   S($('.bgblur',el),{transform:`scale(${1.1+kb*.08})`});
   S($('.hdr',el),{opacity:lerp(t,[2,14],[0,1])});
   const fr=spring(t-2,{damping:15,stiffness:90}); S($('.frame',el),{transform:`translateY(${(1-fr)*260}px) scale(${.85+.15*fr})`,opacity:Math.min(1,fr*2)});
   const [x0,y0,s0,x1,y1,s1]=cfg.kb||[0,0,1.02,-30,-10,1.16]; S($('.frame .ph',el),{transform:`translate(${x0+(x1-x0)*kb}px,${y0+(y1-y0)*kb}px) scale(${s0+(s1-s0)*kb})`});
   S($('.label',el),{opacity:lerp(t,[8,20],[0,1]),letterSpacing:`${lerp(t,[8,30],[2,8],eo)}px`});
   const n=spring(t-10,{damping:14,stiffness:120}); S($('.pname',el),{transform:`translateY(${(1-n)*100}px)`,opacity:Math.min(1,n*1.5)});
   S($('.pdesc',el),{opacity:lerp(t,[22,36],[0,1]),transform:`translateY(${lerp(t,[22,38],[30,0],eo)}px)`});
   pops(el,'.chip',t-30,6); pops(el,'.perk',t-44,7); S($('.foot',el),{transform:`translateY(${(1-spring(t-12,{damping:16}))*160}px)`});
   const pr=$('.price',el); if(pr){ const s=spring(t-14,{damping:10,stiffness:120}); S(pr,{transform:`scale(${s}) rotate(${(1-s)*-6}deg)`,opacity:Math.min(1,s*2)});
     const v=+$('b',pr).dataset.v, k=lerp(t,[18,46],[0,1],eo); $('b',pr).textContent=(k>=1?v:Math.round(v*k/1000)*1000).toLocaleString('tr-TR'); }
   const ins=$('.inset',el); if(ins){const s=spring(t-(cfg.inset_at||60),{damping:11,stiffness:110}); S(ins,{transform:`scale(${s}) rotate(${(1-s)*-25+4}deg)`,opacity:Math.min(1,s*2)});} },
 greeting(el,t,d){ field($('canvas',el),t,'#D4A445',.09); dust($('canvas',el),t,'#F5D58A');
   const up=lerp(t,[0,20],[0,1],eio); S(el,{clipPath:`circle(${up*140}% at 50% 50%)`});
   S($('.glogo',el),{transform:`scale(${spring(t-8,{damping:11,stiffness:120})})`});
   S($('.gkick',el),{opacity:lerp(t,[12,24],[0,1]),letterSpacing:`${lerp(t,[12,40],[2,10],eo)}px`});
   words(el,t-18); const n=$$('.wd',el).length;
   S($('.gline',el),{transform:`scaleX(${lerp(t,[22+n*4,40+n*4],[0,1],eo)})`});
   S($('.gsub',el),{opacity:lerp(t,[30+n*4,46+n*4],[0,1]),transform:`translateY(${lerp(t,[30+n*4,48+n*4],[40,0],eo)}px)`});
   const cm=$('.cami',el); if(cm){ const c=spring(t-10,{damping:16,stiffness:60}); S(cm,{opacity:Math.min(1,c*1.3),transform:`translateY(${(1-c)*180}px) scale(${.92+.08*c})`}); const im=$('img',cm); if(im) S(im,{transform:`scale(${lerp(t,[0,d],[1,1.1])})`});
     S($('.hilal',el),{opacity:lerp(t,[16,34],[0,1]),transform:`rotate(${lerp(t,[16,d],[-20,6])}deg)`}); } },
 list(el,t,d){ field($('canvas',el),t+40,'#2F5737',.05);
   const up=lerp(t,[0,22],[0,1],eio); S(el,{clipPath:`polygon(0 ${100-up*100+(1-up)*9}%,100% ${100-up*100}%,100% 100%,0 100%)`});
   S($('.hdr',el),{transform:`translateX(${(1-spring(t,{damping:16}))*-500}px)`});
   S($('.kick',el),{transform:`scale(${spring(t-6,{damping:9,stiffness:150})})`});
   const tt=spring(t-10,{damping:14}); S($('.ltitle',el),{opacity:Math.min(1,tt*1.5),transform:`translateY(${(1-tt)*80}px)`});
   $$('.litem',el).forEach((it,i)=>{ const s=spring(t-26-i*14,{damping:13,stiffness:110}); S(it,{transform:`translateX(${(1-s)*1100}px) rotate(${(1-s)*5}deg)`});
     S($('b',it),{transform:`scale(${spring(t-32-i*14,{damping:8,stiffness:170})})`}); });
   S($('.foot',el),{transform:`translateY(${(1-spring(t-12,{damping:16}))*160}px)`}); },
 quote(el,t,d){ field($('canvas',el),t+40,'#2F5737',.05);
   const up=lerp(t,[0,22],[0,1],eio); S(el,{clipPath:`polygon(0 ${100-up*100+(1-up)*9}%,100% ${100-up*100}%,100% 100%,0 100%)`});
   S($('.hdr',el),{transform:`translateX(${(1-spring(t,{damping:16}))*-500}px)`});
   const a=spring(t-6,{damping:11,stiffness:110}); S($('.qava',el),{transform:`scale(${a})`});
   const kb=lerp(t,[0,d],[1,1.1]); S($('.qava',el),{backgroundSize:`auto ${kb*(+el.dataset.zoom||100)}%`});
   const qf=$('.qfoto',el); if(qf){ const s=spring(t-4,{damping:14,stiffness:100}); S(qf,{transform:`translateX(-50%) translateY(${(1-s)*-200}px) scale(${.9+.1*s})`,opacity:Math.min(1,s*2)});
     S($('img',qf),{transform:`scale(${lerp(t,[0,d],[1,1.05])})`}); }
   $$('.qstars i',el).forEach((st,i)=>{const s=spring(t-16-i*4,{damping:8,stiffness:170}); S(st,{transform:`scale(${s}) rotate(${(1-s)*-90}deg)`,opacity:Math.min(1,s*2)});});
   S($('.qmark',el),{opacity:lerp(t,[30,40],[0,.9]),transform:`translateY(${lerp(t,[30,44],[-40,0],eo)}px)`});
   $$('.qtext span',el).forEach((sp,i)=>S(sp,{opacity:lerp(t,[36+i*22,52+i*22],[.08,1])}));
   const n=spring(t-50,{damping:14}); S($('.qname',el),{opacity:Math.min(1,n),transform:`translateY(${(1-n)*50}px)`});
   S($('.qloc',el),{opacity:lerp(t,[58,72],[0,1])});
   S($('.foot',el),{transform:`translateY(${(1-spring(t-12,{damping:16}))*160}px)`}); },
 gece(el,t,d){ const cv=$('canvas',el); cv.getContext('2d').clearRect(0,0,1080,1920); dust(cv,t,'#F5D58A');
   S(el,{opacity:lerp(t,[0,10],[0,1])});
   const a=spring(t-4,{damping:12,stiffness:70}); S($('.ay',el),{transform:`scale(${a}) rotate(${lerp(t,[0,d],[-25,0])}deg)`,opacity:Math.min(1,a)});
   S($('.glogo',el),{opacity:lerp(t,[6,18],[0,1])});
   S($('.gkick',el),{opacity:lerp(t,[12,24],[0,1]),letterSpacing:`${lerp(t,[12,40],[2,10],eo)}px`}); words(el,t-16);
   const n=$$('.wd',el).length; S($('.gline',el),{transform:`scaleX(${lerp(t,[20+n*4,36+n*4],[0,1],eo)})`});
   S($('.gsub',el),{opacity:lerp(t,[28+n*4,44+n*4],[0,1])});
   const c=spring(t-8,{damping:16,stiffness:55}); S($('.cami',el),{transform:`translateY(${(1-c)*420}px)`,opacity:Math.min(1,c*1.5)}); },
 galeri(el,t0,d){ const cfg=SCENES[el.dataset.i], kb=lerp(t0,[0,d],[0,1]), st=cfg.stil||'deste', P=cfg.periyot||42;
   // anlik: videonun İLK sahnesi (kanca) — yazı, fiyat ve rozetler ilk karede hazır; kartlar hemen gelir (kullanıcı kararı 06.11.2026)
   // hizli: sonraki ürün sahneleri — tüm gecikmeler kısalır
   const t = cfg.anlik ? t0+80 : (cfg.hizli ? t0*1.8 : t0), tk = cfg.anlik ? t0+40 : (cfg.hizli ? t0*1.6 : t0);  // 03.12.2026: anlik'ta büyük kart da ilk karede hazır
   S($('.tfbg',el),{transform:`scale(${1.12-0.1*kb}) translateY(${-30*kb}px)`}); if(cfg.anlik) S($('.tfbg',el),{transform:`scale(${1.18-0.16*kb}) translateY(${-30*kb}px)`});
   S($('.hdr',el),{opacity:lerp(t,[2,14],[0,1])});
   const k=spring(t-6,{damping:14,stiffness:120}); S($('.kick',el),{transform:`scale(${k})`,opacity:Math.min(1,k*2)});
   const sr=$('.serit',el); if(sr){ const q=spring(t-2,{damping:12,stiffness:130}); S(sr,{transform:`scale(${q*(1+0.03*Math.sin(t0*0.25))})`,opacity:Math.min(1,q*2),transformOrigin:'left center'}); }
   words(el,t-10);
   S($('.tfsub',el),{opacity:lerp(t,[22,36],[0,1])});
   const cards=$$('.gk',el), n=cards.length, ent=spring(tk-8,{damping:15,stiffness:80});
   cards.forEach((c,i)=>{ let tr='',op=1,z=0;
     if(st==='deste'){ const tt=Math.max(0,tk-30); let dd=((i*P-tt)%(n*P)+n*P)%(n*P)/P;  // 0 = öndeki
       if(dd>n-0.35){ const f=(dd-(n-0.35))/0.35; tr=`translateX(${-1300*(1-f)}px) rotate(${-22*(1-f)}deg)`; z=200; op=1; }
       else { const fl=Math.floor(dd), fr=dd-fl, e=fl+eio(fr); tr=`translateY(${-24*e}px) scale(${1-0.06*e}) rotate(${(i%2?3:-3)*Math.min(e,1)}deg)`; z=100-e*10; op=e>2.6?0:1; }
       tr=`translateY(${(1-ent)*700}px) `+tr; op*=Math.min(1,ent*3); }
     else if(st==='karusel'){ const tt=Math.max(0,tk-24)/P, fl=Math.floor(tt), stp=fl+eio(tt-fl); const a=(i-stp)*2*Math.PI/n, R=cfg.yaricap||430;
       const x=Math.sin(a)*R, zz=Math.cos(a); tr=`translateX(${x}px) translateZ(${(zz-1)*R}px) rotateY(${a*180/Math.PI}deg) scale(${0.7+0.3*ent})`; z=Math.round(zz*100); op=(0.35+0.65*(zz+1)/2)*Math.min(1,ent*1.5); }
     else { const ts=14+i*(cfg.aralik||26), s2=spring(tk-ts,{damping:11,stiffness:120}); const r=((i*37)%17-8);
       tr=`translate(${((i*53)%7-3)*28}px,${(1-s2)*-1400+((i*29)%5-2)*24}px) rotate(${r*(0.6+0.4*s2)}deg) scale(${1.25-0.25*s2})`; z=i; op=s2>0.01?1:0; }
     S(c,{transform:tr,opacity:op,zIndex:z}); });
   const pr=$('.price',el); if(pr){ const s=spring(t-30,{damping:10,stiffness:120}); S(pr,{transform:`scale(${s})`,opacity:Math.min(1,s*2)});
     const v=+$('b',pr).dataset.v, kk=lerp(t,[32,60],[0,1],eo); $('b',pr).textContent=(kk>=1?v:Math.round(v*kk/1000)*1000).toLocaleString('tr-TR'); }
   const bf=$('.bfiyat',el); if(bf){ const q=spring(t-36,{damping:11,stiffness:120}); S(bf,{transform:`scale(${q*(1+0.025*Math.sin(t0*0.22))})`,opacity:Math.min(1,q*2),transformOrigin:'left center'}); }
   pops(el,'.perk',t-48,7); pops(el,'.chip',t-40,6); S($('.foot',el),{transform:`translateY(${(1-spring(t-12,{damping:16}))*160}px)`}); },
 kredi(el,t0,d){ const t=t0+80, kb=lerp(t0,[0,d],[0,1]);
   S($('.tfbg',el),{transform:`scale(${1.15-0.1*kb})`}); S($('.hdr',el),{opacity:1});
   const p=1+0.035*Math.sin(t0*0.22); S($('.kr-bant',el),{transform:`rotate(-3deg) scale(${p})`});
   S($('.kr-dev',el),{transform:`scale(${1+0.02*Math.sin(t0*0.22+1.2)})`});
   $$('.kk',el).forEach((c,i)=>{ const s=spring(t0-4-i*7,{damping:12,stiffness:110}); S(c,{transform:`translateY(${(1-s)*500+Math.sin(t0*0.08+i)*6}px) rotate(${(i-1)*5}deg)`,opacity:Math.min(1,s*2)}); });
   pops(el,'.perk',t-48,7); S($('.foot',el),{transform:'translateY(0px)'}); },
 tamfoto(el,t,d){ const cfg=SCENES[el.dataset.i], kb=lerp(t,[0,d],[0,1]); const [x0,y0,s0,x1,y1,s1]=cfg.kb||[0,0,1.14,0,-40,1.02];
   S($('.tfbg',el),{transform:`translate(${x0+(x1-x0)*kb}px,${y0+(y1-y0)*kb}px) scale(${s0+(s1-s0)*kb})`});
   S($('.hdr',el),{opacity:lerp(t,[2,14],[0,1])});
   const k=spring(t-6,{damping:14,stiffness:120}); S($('.kick',el),{transform:`scale(${k})`,opacity:Math.min(1,k*2)});
   words(el,t-10); const n=$$('.wd',el).length;
   S($('.tfsub',el),{opacity:lerp(t,[16+n*4,30+n*4],[0,1]),transform:`translateY(${lerp(t,[16+n*4,32+n*4],[30,0],eo)}px)`});
   $$('.tfitem',el).forEach((x,i)=>{const s=spring(t-(26+n*4)-i*9,{damping:15,stiffness:120}); S(x,{transform:`translateX(${(1-s)*-700}px)`,opacity:Math.min(1,s*1.5)});});
   pops(el,'.chip',t-(28+n*4),6); pops(el,'.perk',t-(40+n*4),7); S($('.foot',el),{transform:`translateY(${(1-spring(t-12,{damping:16}))*160}px)`}); },
 fotomesaj(el,t0,d){ const cfg=SCENES[el.dataset.i]||{}; const t=cfg.anlik?t0+90:t0;  // anlik (04.12.2026): dini videonun ilk sahnesi, yazı ilk karede hazır (kapak)
   S(el,{opacity:cfg.anlik?1:lerp(t,[0,14],[0,1])});
   S($('.fmfoto',el),{transform:`scale(${lerp(t0,[0,d],[1.08,1.0])})`});
   S($('.glogo',el),{opacity:lerp(t,[8,20],[0,1])}); const ca=$('.camiad',el); if(ca) S(ca,{opacity:lerp(t,[14,30],[0,1])}); S($('.hilal',el),{opacity:lerp(t,[10,24],[0,1]),transform:`rotate(${lerp(t,[0,d],[-15,5])}deg)`});
   S($('.gkick',el),{opacity:lerp(t,[16,28],[0,1]),letterSpacing:`${lerp(t,[16,44],[2,10],eo)}px`}); words(el,t-20);
   const n=$$('.wd',el).length; S($('.gline',el),{transform:`scaleX(${lerp(t,[24+n*4,40+n*4],[0,1],eo)})`});
   S($('.gsub',el),{opacity:lerp(t,[32+n*4,48+n*4],[0,1])}); },
 outro(el,t,d){ field($('canvas',el),t,'#D4A445',.08); dust($('canvas',el),t,'#D4A445');
   S(el,{clipPath:`circle(${lerp(t,[0,22],[0,140],eio)}% at 50% 72%)`});
   S($('.endhalo',el),{transform:`scale(${spring(t-6,{damping:12,stiffness:90})})`});
   S($('.endlogo',el),{transform:`scale(${spring(t-10,{damping:10,stiffness:110})}) rotate(${(1-spring(t-10))*-20}deg)`});
   [['.brand',18],['.city',23]].forEach(([q,dl])=>{const s=spring(t-dl,{damping:14}); S($(q,el),{opacity:Math.min(1,s),transform:`translateY(${(1-s)*60}px)`});});
   const url=el.dataset.web, k=Math.floor(lerp(t,[28,54],[0,url.length])); $('.web',el).textContent=url.slice(0,k)+((k<url.length&&t>26&&t%10<5)?'|':'');
   $$('.tel',el).forEach((x,i)=>{const s=spring(t-30-i*6,{damping:13,stiffness:120}); S(x,{opacity:Math.min(1,s*1.5),transform:`translateX(${(1-s)*(i?600:-600)}px)`});});
   if(!$('.cta',el)) return;
   const cs=spring(t-52,{damping:9,stiffness:140}); S($('.cta',el),{transform:`translateX(-50%) scale(${cs})`});
   const cr=$('.cta',el).getBoundingClientRect(), p=((t-60)%30)/30;
   S($('.ring',el),{display:t>60?'block':'none',left:cr.left+'px',top:cr.top+'px',width:cr.width+'px',height:cr.height+'px',transform:`scale(${1+p*.35})`,opacity:1-p}); }
};
window.renderFrame=function(f){
  $$('.sc').forEach((el,i)=>{ const s=SCENES[i], t=f-s.start, vis=t>=-1 && t<s.dur+ (s.overlap||0);
    el.style.visibility=vis?'visible':'hidden'; if(vis) R[s.type](el,t,s.dur); });
  // altın geçiş silmesi
  $$('.wipe,.wipe2').forEach(w=>w.style.left='-2000px');
  for(const w of SCENES.filter(s=>s.wipe)){ const t=f-w.start+10; if(t<0||t>22) continue; const x=lerp(t,[0,22],[1300,-1900],eio);
    S($('.wipe'),{left:x+'px'}); S($('.wipe2'),{left:(x+700)+'px'}); }
};
"""

def esc(s): return html.escape(s)
FOOT = (f'<div class="abs foot" style="left:0;right:0;bottom:0;height:150px;background:rgba(20,40,26,.92);border-top:6px solid var(--au);color:#fff;'
        f'display:flex;align-items:center;justify-content:center;font-size:38px;font-weight:600;letter-spacing:1px">{WEB}</div>')

TELEFONLAR = ["0543 509 19 01", "0535 601 99 17"]


def title_html(t):
    # [ ... ] içindeki TÜM kelimeler altın olur (çok kelimeli vurgu destekli)
    out, ic = [], False
    for w in t.split():
        bas = w.startswith("[") or ic
        if w.startswith("["): ic = True
        g = bas
        if "]" in w: ic = False
        out.append(f'<span class="wd{" gold" if g else ""}"><i>{esc(w.replace("[", "").replace("]", ""))}</i></span>')
    return "".join(out)

def hdr(logo): return f'<div class="hdr abs"><img src="{logo}"><div><b>YÜKSEL TARIM</b><span>DENİZLİ</span></div></div>'

def build(cfg):
    logo, green, gold = uri("assets/logo.png"), uri("assets/logo_green.png"), uri("assets/logo_gold.png")
    brand = "".join(f"<i>{c if c != ' ' else '&nbsp;'}</i>" for c in "YÜKSEL TARIM")
    scenes, parts, f = [], [], 0
    for i, s in enumerate(cfg["scenes"]):
        s = dict(s); s["start"] = f; t = s["type"]
        if t == "intro":
            s.setdefault("dur", 80)
            parts.append(f'<div class="sc"><canvas width="1080" height="1920"></canvas><div class="halo abs" style="top:600px"></div>'
                         f'<div class="lg"><img src="{green}"><img class="la" src="{gold}"><div class="glint" style="-webkit-mask:url({logo}) center/contain no-repeat"></div></div>'
                         f'<div class="brand abs" style="top:1290px">{brand}</div><div class="city abs" style="top:1400px">DENİZLİ</div></div>')
        elif t == "headline":
            s.setdefault("dur", 95)
            longest = max(len(w.strip("[]")) for w in s["title"].split()); fs = min(130, int(1450 / max(longest, 6)))
            parts.append(f'<div class="sc" style="background:var(--cr);color:var(--g)"><canvas width="1080" height="1920"></canvas>'
                         f'<img class="wm abs" src="{logo}" style="width:900px;right:-260px;bottom:200px;opacity:.06">'
                         f'<div class="hdr abs" style="color:var(--g)"><img src="{logo}"><div><b>YÜKSEL TARIM</b><span>DENİZLİ</span></div></div>'
                         f'<div class="abs" style="left:64px;right:150px;top:290px;bottom:420px;display:flex;flex-direction:column;justify-content:center">'
                         f'<div class="kick" style="align-self:flex-start">{esc(s["kicker"])}</div>'
                         f'<div class="title" style="margin-top:30px;font-size:{fs}px;color:var(--g)">{title_html(s["title"])}</div>'
                         f'<div style="margin-top:34px;font-size:40px;line-height:1.4;color:#3d4b40">{esc(s.get("sub",""))}</div></div><div class="brush"></div></div>')
        elif t == "hero":
            s.setdefault("dur", 130)
            chips = "".join(f'<div class="chip">{c}</div>' for c in s.get("chips", []))
            from PIL import Image as _I
            iw, ih = _I.open(ROOT / s["image"]).size; top = s.get("img_top", 640); bottom = top + int(s.get("img_w", 1000) * ih / iw)
            s["img_top"] = top; floor_y, desc_y = bottom - 50, bottom + 70
            parts.append(f'<div class="sc" style="background:linear-gradient(#0f2014,#1d3a25)"><canvas width="1080" height="1920"></canvas><div class="spot abs"></div>'
                         f'<div class="ghost abs" style="top:720px">{esc(s.get("ghost",""))}</div>{hdr(logo)}'
                         f'<div class="label abs" style="top:300px">{esc(s["label"])}</div><div class="pname abs" style="top:350px">{esc(s["name"])}</div>'
                         f'<div class="floor abs" style="top:{floor_y}px"></div><div class="hero abs" style="top:{s.get("img_top",760)}px;width:{s.get("img_w",1000)}px"><img src="{uri(s["image"])}"></div>'
                         f'<div class="pdesc abs" style="top:{desc_y}px">{esc(s.get("desc",""))}</div><div class="chips abs" style="top:{desc_y+140}px">{chips}</div>{FOOT}</div>')
        elif t == "photo":
            # GÜVENLİ ALAN: Facebook akışı 9:16'yı ortadan 4:5 kırpar (üst/alt ~285px), TikTok altta ~420px ve sağda
            # ~150px'i butonlarla kaplar. Önemli her şey y 285-1480, x 64-930 içinde kalır.
            s.setdefault("dur", 100)
            im = uri(s["image"]); fh = min(s.get("frame_h", 540), 560); FY = 500
            chips = "".join(f'<div class="chip">{c}</div>' for c in s.get("chips", []))
            inset = ""
            if s.get("inset"):
                inset = (f'<div class="inset abs" style="right:40px;top:{FY+fh-200}px;width:360px"><img src="{uri(s["inset"])}">'
                         f'<div class="cap">{esc(s.get("inset_cap",""))}</div></div>')
            y = FY + fh + 60
            price = ""
            if s.get("price"):
                price = (f'<div class="price abs" style="top:{y+40}px"><small>{esc(s.get("price_label","KAMPANYA FİYATI"))}</small>'
                         f'<b data-v="{int(s["price"])}">0</b><span>TL</span></div>')
                y += 190
            perks = ""
            if s.get("perks"):
                perks = (f'<div class="perks abs" style="top:{y}px;right:150px">' +
                         "".join(f'<div class="perk"><i>✓</i>{esc(x)}</div>' for x in s["perks"]) + '</div>')
                alt = ""
            else:
                alt = (f'<div class="pdesc abs" style="top:{y}px;right:150px">{esc(s.get("desc",""))}</div>'
                       f'<div class="chips abs" style="top:{y+120}px;right:150px">{chips}</div>')
            parts.append(f'<div class="sc" data-i="{i}"><div class="bgblur abs" style="background-image:url({im})"></div>{hdr(logo)}'
                         f'<div class="label abs" style="top:300px">{esc(s["label"])}</div><div class="pname abs" style="top:345px;font-size:{min(s.get("name_fs",120),120)}px">{esc(s["name"])}</div>'
                         f'<div class="frame abs" style="top:{FY}px;height:{fh}px"><div class="ph" style="background-image:url({im})"></div></div>'
                         f'{alt}{inset}{price}{perks}{FOOT}</div>')
        elif t == "greeting":
            s.setdefault("dur", 150)
            bg = s.get("bg", "#14281A")
            if s.get("cami"):  # dini günler: özgün cami silüeti + hilal (motor/cami.py)
                sys.path.insert(0, str(ROOT)); from cami import cami_svg
                longest = max(len(w.strip("[]")) for w in s["title"].split()); fs = min(100, int(1350 / max(longest, 6)))
                hilal = ('<svg class="hilal abs" viewBox="0 0 100 100" style="right:120px;top:300px"><defs><mask id="hm"><rect width="100" height="100" fill="white"/>'
                         '<circle cx="62" cy="42" r="36" fill="black"/></mask></defs><circle cx="48" cy="50" r="40" fill="#F5D58A" mask="url(#hm)"/>'
                         '<polygon points="80,30 83,38 92,38 85,43 88,52 80,46 72,52 75,43 68,38 77,38" fill="#F5D58A"/></svg>')
                parts.append(f'<div class="sc" style="background:radial-gradient(ellipse at 50% 30%,{s.get("bg2","#2F5737")},{bg} 72%)"><canvas width="1080" height="1920"></canvas>'
                             f'{hilal}<img class="glogo abs" src="{logo}" style="top:300px;left:64px;margin-left:0;width:110px">'
                             f'<div class="gcol abs" style="top:470px"><div class="gkick">{esc(s.get("kicker",""))}</div>'
                             f'<div class="gtitle" style="font-size:{fs}px">{title_html(s["title"])}</div>'
                             f'<div class="gline"></div><div class="gsub" style="font-size:38px">{esc(s.get("sub",""))}</div></div>'
                             + (f'<div class="cami abs" style="left:90px;right:90px;top:{s.get("cami_y",1000)}px;height:470px;opacity:0;border-radius:30px;overflow:hidden;border:6px solid #D4A445;box-shadow:0 30px 70px rgba(0,0,0,.5)">'
                              f'<img src="{uri(s["foto"])}" style="width:100%;height:100%;object-fit:cover;display:block"></div>' if s.get("foto") else
                              f'<div class="cami abs" style="top:{s.get("cami_y",960)}px;opacity:0">{cami_svg(1080, 520)}</div>') + f'{FOOT}</div>')
                scenes.append(s); f += s["dur"]; continue
            longest = max(len(w.strip("[]")) for w in s["title"].split()); fs = min(140, int(1500 / max(longest, 6)))
            parts.append(f'<div class="sc" style="background:radial-gradient(ellipse at 50% 40%,{s.get("bg2","#2F5737")},{bg} 70%)"><canvas width="1080" height="1920"></canvas>'
                         f'<div class="halo abs" style="top:300px;width:300px;height:300px;margin-left:-150px"></div><img class="glogo abs" src="{logo}" style="top:370px">'
                         f'<div class="gcol abs"><div class="gkick">{esc(s.get("kicker",""))}</div>'
                         f'<div class="gtitle" style="font-size:{fs}px">{title_html(s["title"])}</div>'
                         f'<div class="gline"></div><div class="gsub">{esc(s.get("sub",""))}</div></div>{FOOT}</div>')
        elif t == "list":
            items = s.get("items", [])
            s.setdefault("dur", 60 + 14 * len(items) + 70)
            li = "".join(f'<div class="litem"><b>{k+1}</b><span>{esc(x)}</span></div>' for k, x in enumerate(items))
            parts.append(f'<div class="sc" style="background:var(--cr);color:var(--g)"><canvas width="1080" height="1920"></canvas>'
                         f'<div class="hdr abs" style="color:var(--g)"><img src="{logo}"><div><b>YÜKSEL TARIM</b><span>DENİZLİ</span></div></div>'
                         f'<div class="abs" style="left:64px;right:150px;top:290px;bottom:420px;display:flex;flex-direction:column;justify-content:center;gap:24px">'
                         f'<div class="kick" style="align-self:flex-start">{esc(s.get("kicker","USTA İPUCU"))}</div>'
                         f'<div class="ltitle">{esc(s["title"])}</div><div style="display:flex;flex-direction:column;gap:22px;margin-top:14px">{li}</div></div>{FOOT}</div>')
        elif t == "quote":
            # müşteri sözü: yuvarlak fotoğraf, 5 yıldız, alıntı (cümle cümle belirir), ad + konum
            cumleler = [c.strip() for c in s["sentences"]]
            s.setdefault("dur", 90 + 22 * len(cumleler) + 40)
            L = sum(len(c) for c in cumleler); qfs = (50 if L < 170 else (44 if L < 260 else 38)) - (6 if s.get("image") else 0)
            # Fotoğraf KIRPILMADAN tam gösterilir (kullanıcı kararı: selfie'lerde işyeri sahibi + müşteri birlikte olur,
            # yuvarlak yüz kırpması yanlış kişiyi müşteri gibi gösterebilir).
            ava, ty = "", 420
            if s.get("image"):
                from PIL import Image as _I
                iw, ih = _I.open(ROOT / s["image"]).size; fw = 780; fh = min(600, int(fw * ih / iw)); fw = int(fh * iw / ih) if fh == 600 else fw
                ava = f'<div class="qfoto abs" style="top:300px;width:{fw}px;height:{fh}px;margin-left:0"><img src="{uri(s["image"])}"></div>'
                ty = 300 + fh + 130
            import math; satir = math.ceil(L * qfs * 0.5 / 880) + len(cumleler) - 1
            s.setdefault("name_y", min(1340, int(ty + 70 + satir * qfs * 1.42 + 50)))
            parts.append(f'<div class="sc" data-zoom="{s.get("zoom",100)}" style="background:var(--cr)"><canvas width="1080" height="1920"></canvas>'
                         f'<img class="wm abs" src="{logo}" style="width:900px;right:-260px;bottom:200px;opacity:.05">'
                         f'<div class="hdr abs" style="color:var(--g)"><img src="{logo}"><div><b>YÜKSEL TARIM</b><span>DENİZLİ</span></div></div>{ava}'
                         f'<div class="qstars abs" style="top:{ty-100}px">' + "".join("<i>★</i>" for _ in range(int(s.get("stars", 5)))) + '</div>'
                         f'<div class="qmark abs" style="top:{ty-40}px">“</div>'
                         f'<div class="abs" style="left:0;right:0;top:{ty+70}px;display:flex;flex-direction:column;gap:14px">'
                         f'<div class="qtext" style="padding:0 90px;font-size:{qfs}px">' + " ".join(f"<span>{esc(c)}</span>" for c in cumleler) + '</div>'
                         f'<div class="qname" style="margin-top:26px">{esc(s["who"])}</div>'
                         f'<div class="qloc">📍 {esc(s.get("where",""))}</div></div>{FOOT}</div>')
        elif t == "galeri":
            # Tam ekran ürün fotoğrafı arka plan + önde diğer fotoğraflar döner (stil: deste | karusel | polaroid). Kullanıcı isteği 01.11.2026.
            s.setdefault("dur", 210)
            im = uri(s["bg"]); cw, ch = s.get("kart_w", 920), s.get("kart_h", 690); cy = s.get("kart_y", 935)
            kartlar = "".join(f'<div class="gk abs" style="left:50%;top:50%;width:{cw}px;height:{ch}px;margin:-{ch//2}px 0 0 -{cw//2}px;border-radius:26px;'
                              f'border:10px solid #fff;background:#fff url({uri(x if isinstance(x,str) else x[0])}) {("center" if isinstance(x,str) else x[1])}/cover;'
                              f'box-shadow:0 30px 70px rgba(0,0,0,.55)"></div>' for x in s["kartlar"])
            if s.get("price") and s.get("baslayan"):
                # "…'den başlayan fiyatlarla" BÜYÜK (kullanıcı uyarısı 07.12.2026: küçük etiketle görseldeki makinenin fiyatı sanılıyordu)
                price = (f'<div class="price" style="position:relative;transform-origin:left center"><b data-v="{int(s["price"])}">0</b><span>TL\'den</span></div>'
                         f'<div class="bfiyat" style="font-size:{s.get("baslayan_fs",58)}px;font-weight:800;color:#fff;background:#b71c1c;padding:10px 26px 12px;border-radius:18px;'
                         f'letter-spacing:1px;box-shadow:0 14px 34px rgba(0,0,0,.45);margin-top:-4px">{esc(s.get("baslayan_yazi","BAŞLAYAN FİYATLARLA"))}</div>')
            else:
                price = (f'<div class="price" style="position:relative;transform-origin:left center"><small>{esc(s.get("price_label","KAMPANYA FİYATI"))}</small>'
                         f'<b data-v="{int(s["price"])}">0</b><span>TL</span></div>') if s.get("price") else ""
            perks = "".join(f'<div class="perk"><i>✓</i>{esc(c)}</div>' for c in s.get("perks", []))
            chips = "".join(f'<div class="chip">{esc(c)}</div>' for c in s.get("chips", []))
            alt_y = s.get("alt_y", cy + ch // 2 + 70)
            serit = (f'<div class="serit" style="font-size:{s.get("serit_fs",46)}px;font-weight:800;color:{s.get("serit_yazi","#fff")};background:{s.get("serit_renk","#c62828")};'
                     f'padding:10px 26px 12px;border-radius:16px;box-shadow:0 12px 30px rgba(0,0,0,.45);letter-spacing:.5px">{esc(s["serit"])}</div>') if s.get("serit") else ""
            parts.append(f'<div class="sc" data-i="{i}" style="background:#0f2014;overflow:hidden">'
                         f'<div class="tfbg abs" style="inset:0;background:url({im}) {s.get("pos","center")}/cover;filter:brightness({s.get("parlak",.8)}) saturate(1.1) blur({s.get("bulanik",0)}px)"></div>'
                         f'<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(10,22,14,.85) 0%,rgba(10,22,14,.5) 20%,rgba(10,22,14,.15) 40%,rgba(10,22,14,.15) 62%,rgba(10,22,14,.7) 80%,rgba(10,22,14,.92) 100%)"></div>'
                         f'{hdr(logo)}'
                         f'<div class="abs" style="left:64px;right:110px;top:{s.get("text_y",285)}px;display:flex;flex-direction:column;align-items:flex-start;gap:16px">'
                         + serit + (f'<div class="kick">{esc(s["kicker"])}</div>' if s.get("kicker") else "")
                         + f'<div class="gtitle" style="text-align:left;font-size:{s.get("fs",96)}px;text-shadow:0 6px 30px rgba(0,0,0,.7)">{title_html(s["title"])}</div>'
                         + (f'<div class="tfsub" style="font-size:38px;font-weight:600;color:#fff;text-shadow:0 3px 18px rgba(0,0,0,.85)">{esc(s["sub"])}</div>' if s.get("sub") else "")
                         + '</div>'
                         f'<div class="abs" style="left:0;right:0;top:{cy}px;height:0;perspective:1600px;transform-style:preserve-3d">{kartlar}</div>'
                         f'<div class="abs" style="left:64px;right:110px;top:{alt_y}px;display:flex;flex-direction:column;gap:18px;align-items:flex-start">'
                         + price + (f'<div class="chips" style="position:static">{chips}</div>' if chips else "")
                         + (f'<div class="perks" style="position:static">{perks}</div>' if perks else "") + f'</div>{FOOT}</div>')
        elif t == "kredi":
            # Kredi/kampanya açılışı (kullanıcı isteği 30.11.2026: "250 bin TL göze çarpsın"): dev rakam + PEŞİNATSIZ bandı ilk karede hazır.
            s.setdefault("dur", 190)
            im = uri(s["bg"])
            kartlar = "".join(f'<div class="kk abs" style="left:{90 + j*310}px;top:{s.get("kart_y",1010)}px;width:290px;height:220px;border-radius:18px;overflow:hidden;'
                              f'border:6px solid #fff;box-shadow:0 18px 40px rgba(0,0,0,.55);background:url({uri(k)}) center/cover"></div>'
                              for j, k in enumerate(s.get("kartlar", [])[:3]))
            perks = "".join(f'<div class="perk"><i>✓</i>{esc(c)}</div>' for c in s.get("perks", []))
            parts.append(f'<div class="sc" data-i="{i}" style="background:#0f2014;overflow:hidden">'
                         f'<div class="tfbg abs" style="inset:0;background-image:url({im});background-size:cover;background-position:center;filter:brightness(.55) saturate(1.1)"></div>'
                         f'<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 32%,rgba(10,22,14,.35),rgba(10,22,14,.85) 75%)"></div>'
                         f'{hdr(logo)}'
                         f'<div class="abs" style="left:40px;right:40px;top:{s.get("ust_y",215)}px;display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center">'
                         f'<div class="kick kr-k" style="font-size:34px">{esc(s.get("kicker",""))}</div>'
                         f'<div class="kr-dev" style="font-size:{s.get("dev_fs",206)}px;font-weight:800;line-height:1.02;color:var(--au);letter-spacing:-4px;'
                         f'text-shadow:0 10px 0 #7a5a12,0 22px 50px rgba(0,0,0,.75)">{esc(s["dev"])}</div>'
                         f'<div class="kr-alt" style="font-size:78px;font-weight:800;color:#fff;line-height:1;margin-top:-6px;text-shadow:0 6px 24px rgba(0,0,0,.8)">{esc(s.get("dev_alt",""))}</div>'
                         f'<div class="kr-bant" style="margin-top:34px;padding:10px 54px 18px;background:#C62828;border-radius:22px;transform:rotate(-3deg);'
                         f'box-shadow:0 16px 40px rgba(0,0,0,.6);border:6px solid #fff"><span style="font-size:{s.get("bant_fs",128)}px;font-weight:900;color:#fff;letter-spacing:2px">{esc(s.get("bant",""))}</span></div>'
                         f'<div class="kr-sub" style="margin-top:30px;font-size:46px;font-weight:700;color:#fff;line-height:1.3;text-shadow:0 4px 20px rgba(0,0,0,.85)">{esc(s.get("sub",""))}</div>'
                         f'</div>{kartlar}'
                         + (f'<div class="perks abs" style="left:64px;right:64px;top:{s.get("perk_y",1290)}px;justify-content:center">{perks}</div>' if perks else "")
                         + "".join(f'<div class="abs kr-not" style="left:64px;right:64px;top:{s.get("not_y",1400)+j*74}px;text-align:center;font-size:44px;font-weight:{800 if j==0 else 600};'
                                   f'color:{"var(--au)" if j==0 else "#fff"};text-shadow:0 4px 18px rgba(0,0,0,.85)">{esc(x)}</div>' for j, x in enumerate(s.get("notlar", [])))
                         + f'{FOOT}</div>')
        elif t == "tamfoto":
            # Dikey TAM EKRAN fotoğraf arka plan (kırpmadan, kullanıcı isteği 30.10.2026) + güvenli alanda yazı (y 285-1480).
            s.setdefault("dur", 120)
            im = uri(s["image"]); ty = s.get("text_y", 300)
            gold = "".join(f'<div class="chip">{esc(c)}</div>' for c in s.get("chips", []))
            perks = "".join(f'<div class="perk"><i>✓</i>{esc(c)}</div>' for c in s.get("perks", []))
            items = "".join(f'<div class="tfitem" style="display:flex;align-items:center;gap:24px;padding:22px 28px;border-radius:26px;background:rgba(10,24,15,.72);'
                            f'border:2px solid rgba(212,164,69,.6);font-size:42px;font-weight:700;color:#fff;box-shadow:0 14px 34px rgba(0,0,0,.4)">'
                            f'<b style="flex:none;width:70px;height:70px;border-radius:50%;background:var(--au);color:var(--gd);display:grid;place-items:center;font-size:38px">{esc(ic)}</b>'
                            f'<span>{esc(x)}</span></div>' for ic, x in [(it if isinstance(it, list) else ["✓", it]) for it in s.get("items", [])])
            alt = s.get("alt_y", 1060)
            parts.append(f'<div class="sc" data-i="{i}" style="background:#0f2014;overflow:hidden">'
                         f'<div class="tfbg abs" style="inset:0;background-image:url({im});background-size:cover;background-position:{s.get("pos","center")};filter:saturate(1.05) brightness({s.get("parlak",1.05)})"></div>'
                         f'<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(10,22,14,.75) 0%,rgba(10,22,14,.55) 28%,rgba(10,22,14,0) 46%,rgba(10,22,14,0) 58%,rgba(10,22,14,.4) 76%,rgba(10,22,14,.7) 100%)"></div>'
                         f'{hdr(logo)}'
                         f'<div class="abs" style="left:64px;right:120px;top:{ty}px;display:flex;flex-direction:column;align-items:flex-start;gap:22px">'
                         + (f'<div class="kick">{esc(s["kicker"])}</div>' if s.get("kicker") else "")
                         + f'<div class="gtitle" style="text-align:left;font-size:{s.get("fs",110)}px;text-shadow:0 6px 30px rgba(0,0,0,.7)">{title_html(s["title"])}</div>'
                         + (f'<div class="tfsub" style="font-size:42px;line-height:1.4;font-weight:600;color:#fff;text-shadow:0 3px 18px rgba(0,0,0,.85)">{esc(s["sub"])}</div>' if s.get("sub") else "")
                         + '</div>'
                         + f'<div class="abs" style="left:64px;right:120px;top:{alt}px;display:flex;flex-direction:column;gap:20px">'
                         + items + (f'<div class="chips" style="position:static">{gold}</div>' if gold else "")
                         + (f'<div class="perks" style="position:static">{perks}</div>' if perks else "") + f'</div>{FOOT}</div>')
        elif t in ("gece", "fotomesaj"):
            # dini günler: "gece" = gece göğü + hilal + altın cami silüeti; "fotomesaj" = yumuşak kenarlı cami fotoğrafı üstünde mesaj
            sys.path.insert(0, str(ROOT)); from cami import cami_svg
            s.setdefault("dur", 130)
            sh = "text-shadow:0 4px 24px rgba(0,0,0,.75);"
            def blok(top, panel=False):
                pn = ("left:60px;right:60px;padding:40px 10px 46px;border-radius:34px;background:rgba(8,20,12,.66);backdrop-filter:blur(6px);"
                      "border:2px solid rgba(212,164,69,.55);box-shadow:0 20px 60px rgba(0,0,0,.45)" if panel else "left:0;right:0")
                return (f'<div class="abs" style="{pn};top:{top}px;display:flex;flex-direction:column;align-items:center;gap:22px">'
                        f'<div class="gkick" style="{sh}{"color:#FFE3A3;font-weight:800;font-size:34px" if panel else ""}">{esc(s.get("kicker",""))}</div>'
                        + (f'<div class="gtitle" style="font-size:{s.get("fs",104)}px;{sh}">{title_html(s["title"])}</div>' if not s.get("dua") else
                           f'<div class="gtitle" style="font-size:{s.get("dua_fs",54)}px;font-weight:700;line-height:1.32;padding:0 30px;{sh}">{title_html(s["dua"])}</div>')
                        + f'<div class="gline"></div><div class="gsub" style="font-size:40px;padding:0 {40 if panel else 90}px;{sh}{"font-weight:600;color:#fff" if panel else ""}">{esc(s.get("sub",""))}</div></div>')
            hil = ('<svg class="hilal abs" viewBox="0 0 100 100" style="right:80px;top:290px;width:120px"><defs><mask id="hm' + str(i) + '"><rect width="100" height="100" fill="white"/>'
                   '<circle cx="62" cy="42" r="36" fill="black"/></mask></defs><circle cx="48" cy="50" r="40" fill="#F5D58A" mask="url(#hm' + str(i) + ')"/>'
                   '<polygon points="80,30 83,38 92,38 85,43 88,52 80,46 72,52 75,43 68,38 77,38" fill="#F5D58A"/></svg>')
            lg = f'<img class="glogo abs" src="{logo}" style="left:64px;top:290px;width:110px;margin-left:0;filter:drop-shadow(0 4px 12px rgba(0,0,0,.6))">'
            if t == "gece":
                parts.append(f'<div class="sc" style="background:linear-gradient(180deg,#0a1428 0%,#14281A 75%)"><canvas width="1080" height="1920"></canvas>'
                             f'<div class="ay abs" style="left:690px;top:250px"></div>{lg}{blok(560)}'
                             f'<div class="cami abs" style="left:-60px;top:1010px;width:1200px">{cami_svg(1080, 520).replace(chr(119)+chr(105)+"dth=\"1080\" height=\"520\"", "width=\"1200\" height=\"578\"", 1)}</div>{FOOT}</div>')
            else:
                im = uri(s["foto"]); stil = s.get("stil", "vinyet")
                if stil == "ust":
                    ft = (f'<div class="fmfoto abs" style="left:0;right:0;top:0;height:1450px;background-image:url({im});background-position:{s.get("pos","center")};-webkit-mask-image:linear-gradient(180deg,#000 0%,#000 55%,transparent 100%)"></div>'
                          '<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(15,32,20,.55) 0%,rgba(15,32,20,0) 22%,rgba(15,32,20,0) 45%,rgba(15,32,20,.6) 70%)"></div>'); ty = 930
                elif stil == "tam":
                    ft = (f'<div class="fmfoto abs" style="inset:0;background-image:url({im});background-position:{s.get("pos","center")};filter:saturate(.9) brightness(.75)"></div>'
                          '<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(15,32,20,.75) 0%,rgba(20,50,30,.35) 35%,rgba(20,50,30,.35) 60%,rgba(15,32,20,.92) 85%)"></div>'); ty = 780
                else:
                    ft = (f'<div class="fmfoto abs" style="left:-60px;right:-60px;top:120px;height:1520px;background-image:url({im});background-position:{s.get("pos","center")};-webkit-mask-image:radial-gradient(ellipse 80% 62% at 50% 50%,#000 58%,transparent 100%)"></div>'
                          '<div class="abs" style="left:0;right:0;top:640px;height:560px;background:radial-gradient(ellipse 70% 60% at 50% 50%,rgba(10,22,14,.6),rgba(10,22,14,0) 75%)"></div>'); ty = 700
                # Kullanıcı isteği 03.12.2026: cami adı fotoğrafın üstünde hafif, göze batmayan küçük yazı
                ad_y = s.get("text_y", ty - 40) - 62
                cad = (f'<div class="camiad abs" style="left:0;right:0;top:{ad_y}px;text-align:center;font-size:27px;font-weight:600;letter-spacing:1px;color:rgba(255,255,255,.72);text-shadow:0 2px 10px rgba(0,0,0,.8)">📍 {esc(s["cami_ad"])}</div>') if s.get("cami_ad") else ""
                parts.append(f'<div class="sc" data-i="{i}" style="background:#0f2014">{ft}{lg}{hil}{cad}{blok(s.get("text_y", ty - 40), panel=True)}{FOOT}</div>')
        elif t == "outro":
            s.setdefault("dur", 115)
            cta = s.get("cta", "Bilgi için hemen arayın")
            tel = s.get("tel", TELEFONLAR) if cta else []
            if tel:
                # Kullanıcı isteği 06.11.2026: kapanışta telefon numaraları (güvenli alan içinde, y ≤ 1480)
                tels = "".join(f'<div class="tel" style="display:flex;align-items:center;justify-content:center;gap:18px;font-size:62px;font-weight:800;color:#fff;letter-spacing:1px">'
                               f'<span style="width:74px;height:74px;border-radius:50%;background:var(--au);display:grid;place-items:center;font-size:40px">📞</span>{esc(n)}</div>' for n in tel)
                parts.append(f'<div class="sc" data-web="{WEB}" style="background:var(--g)"><canvas width="1080" height="1920"></canvas>'
                             f'<div class="endhalo abs" style="top:330px;transform-origin:center"></div><img class="endlogo abs" src="{logo}" style="left:50%;top:434px;width:300px;margin-left:-150px">'
                             f'<div class="brand abs" style="top:805px;font-size:70px;letter-spacing:4px">YÜKSEL TARIM</div><div class="city abs" style="top:900px;letter-spacing:14px">DENİZLİ</div>'
                             f'<div class="web abs" style="top:975px"></div>'
                             f'<div class="ring abs" style="top:1075px"></div><div class="cta abs" style="top:1075px">{esc(cta)}</div>'
                             f'<div class="tels abs" style="left:0;right:0;top:1225px;display:flex;flex-direction:column;gap:24px">{tels}</div></div>')
            else:
                parts.append(f'<div class="sc" data-web="{WEB}" style="background:var(--g)"><canvas width="1080" height="1920"></canvas>'
                         f'<div class="endhalo abs" style="top:500px"></div><img class="endlogo abs" src="{logo}" style="left:50%;top:591px;width:330px;margin-left:-165px">'
                         f'<div class="brand abs" style="top:1000px;font-size:74px;letter-spacing:4px">YÜKSEL TARIM</div><div class="city abs" style="top:1100px;letter-spacing:14px">DENİZLİ</div>'
                         f'<div class="web abs" style="top:1220px"></div>'
                         + (f'<div class="ring abs" style="top:1340px"></div><div class="cta abs" style="top:1340px">{esc(cta)}</div>' if cta else '') + '</div>')
        scenes.append(s); f += s["dur"]
    doc = (f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(parts)}'
           f'<div class="wipe2"></div><div class="wipe"></div><script>{JS.replace("__SCENES__", json.dumps(scenes))}</script></body></html>')
    return doc, f

def render(cfg, out_mp4, only=None):
    doc, total = build(cfg)
    frames = only or range(total)
    tmp = pathlib.Path(tempfile.mkdtemp())
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H})
        pg.set_content(doc); pg.wait_for_timeout(600)
        for i, f in enumerate(frames):
            pg.evaluate(f"window.renderFrame({f})"); pg.screenshot(path=str(tmp / f"f{i:05d}.png"))
        b.close()
    if only: return tmp
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(tmp / "f%05d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out_mp4], check=True)
    shutil.rmtree(tmp); return out_mp4, total / FPS

if __name__ == "__main__":
    cfg = json.loads(pathlib.Path(sys.argv[1]).read_text())
    if len(sys.argv) > 3: print(render(cfg, None, [int(x) for x in sys.argv[3].split(",")]))
    else: print(render(cfg, sys.argv[2]))
