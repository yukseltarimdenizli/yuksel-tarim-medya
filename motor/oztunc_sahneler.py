"""#28 'Mibzer mi, fırfır mı?' videosunun Öztunç eki (kullanıcı isteği 31.12.2026, yazı tarzı: 3. seçenek; fiyat YOK).
ozsahne: tam ekran gerçek fotoğraf(lar) + eğik beyaz yazı + sarı bant. p: foto [[dosya, bas_kelime|kare, [fx,fy,s], [fx,fy,s]]...], tip (acilis|stok|olcu|cagri)"""
import base64, pathlib, json
import dayi_video as dv
from toprak_sahneler import _kt
B = pathlib.Path(__file__).resolve().parent; F = B.parent / "dayi_ses/28ek/foto"
b64 = lambda q: base64.b64encode(pathlib.Path(q).read_bytes()).decode()
OLCU = [("12", "li"), ("14", "lü"), ("16", "lı"), ("18", "li"), ("20", "li"), ("22", "li")]


def harf(m, g):
    return "".join(f'<span class="hrf" data-t="{g + i * 1.6:.1f}">{c}</span>' for i, c in enumerate(m))


def s_oz(p):
    A = p["_a"]; bas = A["bas"]; g = ""
    for i, (f, _, a, b) in enumerate(p["foto"]):
        son = bas[i + 1] if i + 1 < len(bas) else 9999
        en, boy = (1449, 2576) if f in ("IMG_2070", "IMG_2071") else (2576, 1449)
        g += f'<g class="ozf" data-k=\'{json.dumps([bas[i], son, A["n"], *a, *b])}\'><image href="data:image/jpeg;base64,{b64(F / (f + ".jpg"))}" width="{en}" height="{boy}"/></g>'
    g += '<defs><linearGradient id="ozg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#06200f" stop-opacity=".62"/><stop offset=".12" stop-color="#06200f" stop-opacity="0"/><stop offset=".40" stop-color="#06200f" stop-opacity="0"/><stop offset=".56" stop-color="#06200f" stop-opacity=".8"/><stop offset=".68" stop-color="#06200f" stop-opacity=".97"/><stop offset="1" stop-color="#06200f"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#ozg)"/>'
    t = p["tip"]
    if t == "acilis":
        h = f'<div class="ozb" style="top:838px;font-size:262px">{harf("ÖZTUNÇ", A["yazi"])}</div><div class="ozs" data-t="{A["bant"]}" style="top:1126px"><b>HUBUBAT MİBZERLERİ</b></div>'
    elif t == "stok":
        h = f'<div class="ozb" style="top:876px;font-size:196px">{harf("SIRA SIRA", 1)}</div><div class="ozs" data-t="{A["bant"]}" style="top:1108px"><b style="font-size:116px">HAZIR STOKTA</b></div>'
    elif t == "olcu":
        h = '<div class="ozh">' + "".join(f'<div class="ozo{" son" if i == 5 else ""}" data-t="{A["o"][i]}"><b>{n}<i>’{e}</i></b></div>' for i, (n, e) in enumerate(OLCU)) + "</div>"
    else:
        rz = "".join(f'<span class="ozr" data-t="{A[k]}">{m}</span>' for k, m in (("takas", "TAKAS"), ("kredi", "5 YIL KREDİ"), ("taksit", "KARTA TAKSİT")))
        h = (f'<div class="ozb" style="top:822px;font-size:140px">{harf("YÜKSEL TARIM’DA", 1)}</div><div class="ozrr">{rz}</div>'
             f'<div class="ozs" data-t="{A["tel"]}" style="top:1086px;left:0;right:0;margin:0 auto;width:940px;text-align:center"><b style="font-size:74px;font-style:italic">0543 509 19 01 · 0535 601 99 17</b></div>'
             f'<div class="ozw" data-t="{A["tel"] + 5}">www.yukseltarimdenizli.com.tr</div>')
    g += f'<!--UST--><foreignObject x="0" y="0" width="1080" height="1920"><div xmlns="http://www.w3.org/1999/xhtml" class="ozk">{h}</div></foreignObject>'
    return g, (540, 900, 1.0, 1.0)


def _a(p, kt, n):
    a = {"n": n, "bas": [q[1] if isinstance(q[1], int) else max(1, _kt(kt, q[1], 40) - 3) for q in p["foto"]]}; t = p["tip"]
    if t == "acilis": a.update(yazi=max(2, _kt(kt, "öztunç", 30) - 6), bant=_kt(kt, "hububat", 50) - 4)
    if t == "stok": a.update(bant=_kt(kt, "hazır", 20) - 4)
    if t == "olcu":
        x, y = 3, _kt(kt, "22", 34) + 4; a["o"] = [round(x + (y - x) * i / 5) for i in range(6)]
    if t == "cagri": a.update(takas=max(3, _kt(kt, "takas", 5) - 2), kredi=_kt(kt, "beş", 35) - 2, taksit=_kt(kt, "kredi", 50) + 6, tel=_kt(kt, "yüksel", 70) - 4)
    return a


dv.SAHNELER["ozsahne"] = s_oz
dv.ANIM_EK["ozsahne"] = _a
FN = "".join(f"@font-face{{font-family:OzBar;font-weight:800;font-style:italic;src:url(data:font/woff2;base64,{b64(B / f'assets/font/barlow-condensed-{s}-800-italic.woff2')});unicode-range:{u}}}"
             for s, u in (("latin-ext", "U+0100-02AF,U+1E00-1EFF"), ("latin", "U+0000-00FF,U+0131,U+2019")))
dv.CSS_EK += FN + """
.ozk{position:absolute;inset:0;width:1080px;height:1920px;font-family:OzBar;font-weight:800;font-style:italic;color:#fff}
.ozb{position:absolute;left:0;width:1080px;text-align:center;line-height:1.1;letter-spacing:-2px;white-space:pre;text-shadow:0 12px 30px rgba(0,0,0,.65)}
.hrf{display:inline-block;white-space:pre}
.ozs{position:absolute;left:50%;transform-origin:0 50%;background:#ffcb2e;padding:4px 44px 12px;box-shadow:14px 14px 0 rgba(12,84,44,.96);overflow:hidden;white-space:nowrap}
.ozs b{display:block;transform:skewX(12deg);font-size:104px;line-height:1.15;color:#0f4527}
.ozs .isk{position:absolute;top:-10%;height:120%;width:90px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.85),transparent)}
.ozh{position:absolute;top:868px;left:95px;width:890px;display:grid;grid-template-columns:repeat(3,1fr);gap:24px 34px}
.ozo{background:#fff;height:170px;display:flex;align-items:center;justify-content:center;box-shadow:12px 12px 0 rgba(12,84,44,.96);color:#0f4527}
.ozo b{font-size:158px;line-height:1;transform:skewX(10deg);letter-spacing:-3px}.ozo i{font-size:74px;letter-spacing:0;margin-left:4px}.ozo.son{background:#ffcb2e}
.ozrr{position:absolute;top:994px;left:0;width:1080px;display:flex;justify-content:center;gap:22px}
.ozr{font-size:54px;line-height:1.2;padding:2px 26px 6px;background:#fff;color:#0f4527}
.ozw{position:absolute;top:1206px;left:0;width:1080px;text-align:center;font-size:58px;line-height:1.15;letter-spacing:1px}
"""
dv.JS_EK += r"""
Object.assign(SAHNE,{ ozsahne(el,t){
  const cik=x=>1-Math.pow(1-Math.max(0,Math.min(1,x)),3);
  $$('.ozf',el).forEach((g,i)=>{ const [a,b,n,x0,y0,s0,x1,y1,s1]=JSON.parse(g.dataset.k); const son=Math.min(b,n); const o=t>=a-0.01&&t<b+6; g.setAttribute('opacity', !o?0:(i===0?1:Math.min(1,(t-a+1)/5)));
    const u=Math.max(0,Math.min(1,(t-a)/(son-a))), e=u*u*(3-2*u)*.6+u*.4, x=x0+(x1-x0)*e, y=y0+(y1-y0)*e, vur=(i>0?.05:.07)*(1-cik((t-a)/9)), s=(s0+(s1-s0)*e)*(1+vur); g.setAttribute('transform',`translate(540 ${640}) scale(${s}) translate(${-x} ${-y})`); });
  $$('.hrf',el).forEach(h=>{ const u=t-+h.dataset.t, e=spring(u,0.24); h.style.opacity=u<=0?0:Math.min(1,u/3); h.style.transform=`translateY(${(1-e)*90}px) scale(${1+.35*Math.max(0,1-u/6)})`; });
  $$('.ozs',el).forEach(b=>{ const u=t-+b.dataset.t, e=cik(u/9); if(!b.querySelector('.isk')){ const k=document.createElement('span'); k.className='isk'; b.appendChild(k); } b.style.opacity=u<=0?0:1; const orta=b.style.width?'0px':'-50%'; b.style.transform=`translateX(${orta}) translateX(${(1-e)*-260}px) skewX(-12deg) scaleX(${.25+.75*e})`; b.querySelector('.isk').style.left=(-20+((u-14)/20)*140)+'%'; });
  $$('.ozo,.ozr',el).forEach(b=>{ const u=t-+b.dataset.t, e=spring(u,0.24); b.style.opacity=u<=0?0:Math.min(1,u/3); b.style.transform=`skewX(-10deg) scale(${Math.max(.01,.4+.6*e)})`; });
  $$('.ozw',el).forEach(b=>{ b.style.opacity=Math.max(0,Math.min(1,(t-+b.dataset.t)/8)); });
}});
"""
