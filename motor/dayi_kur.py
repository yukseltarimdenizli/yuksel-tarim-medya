import json, re, subprocess, sys, os
FIYAT=int(os.environ.get('FIYAT','65000'))
sys.path.insert(0,'/home/claude/yuksel-tarim-medya/motor'); import el_ses
N=sys.argv[1]; W=f'/tmp/is/dayi{N}'; S=f'/home/claude/yuksel-tarim-medya/dayi_ses/{N}'  # genel surum: python3 motor/dayi_kur.py <N>; akis = motor/dayi<N>_akis.py
def satirlar(f): return [l.strip() for l in open(f) if l.strip()]
def grupla(ws, lines):
    out=[]; i=0
    for s in lines:
        n=len(s.split()); g=ws[i:i+n]; i+=n
        assert [w for w,_,_ in g]==s.split(), (g, s)
        out.append(g)
    assert i==len(ws); return out
LD=satirlar(f'{S}/dayi_prompt.txt'); LU=satirlar(f'{S}/usta_prompt.txt')
WD=el_ses.kelime_zamanlari(f'{S}/dayi_zaman.json'); WU=el_ses.kelime_zamanlari(f'{S}/usta_zaman.json')
GD=grupla(WD,LD); GU=grupla(WU,LU)
DUR={'dayi':float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{S}/dayi.mp3'],capture_output=True,text=True).stdout),
     'usta':float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{S}/usta.mp3'],capture_output=True,text=True).stdout)}
import array, math
def _prof(nm):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'{S}/{nm}.mp3','-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout
    return array.array('h',raw)
PR={'dayi':_prof('dayi'),'usta':_prof('usta')}
def _db(A,t):
    i=int(t*8000); seg=A[max(0,i-200):i+200]; return 20*math.log10(max(1,math.sqrt(sum(x*x for x in seg)/max(1,len(seg))))/32768)
def kes(G, dur, nm):
    A=PR[nm]
    seg=[[g[0][1], g[-1][2]] for g in G]
    for i in range(len(seg)-1):
        pe, ns = seg[i][1], seg[i+1][0]
        # sessiz aralık ara: ns-0.06'dan geriye doğru, pe-0.8'e kadar; -70 dB altındaki en geç noktanın biraz gerisi
        adaylar=[round(ns-0.06-k*0.01,3) for k in range(int((ns-0.06-(pe-0.8))*100))]
        sessiz=[t for t in adaylar if _db(A,t)<-70]
        if sessiz:
            # en geç sessiz noktadan başlayıp sessizliğin ortasına kay
            son=sessiz[0]; ilk=son
            for t in sessiz[1:]:
                if abs(t-(ilk-0.01))<0.006: ilk=t
                else: break
            cut=(son+ilk)/2
        else:
            cut=min(adaylar,key=lambda t:_db(A,t)); print('UYARI sessizlik yok',nm,i,round(cut,2),round(_db(A,cut)))
        seg[i][1]=round(cut,3); seg[i+1][0]=round(cut,3)
    seg[0][0]=max(0,seg[0][0]-0.05); seg[-1][1]=round(min(dur, seg[-1][1]+0.25),3)
    return seg
SD=kes(GD,DUR['dayi'],'dayi'); SU=kes(GU,DUR['usta'],'usta')
OKUNUS=[('On ikiliden',"12'liden"),('yirmi ikiliye',"22'liye"),('İki bin yirmi yedide',"2027'de"),('Çe Ka Se','ÇKS'),('İki bin dokuzdan',"2009'dan"),('iki bin yirmi yedi','2027')]
if N=='28ek': OKUNUS.append(('Tarıma',"Tarım'a"))
temiz=lambda s: re.sub(r'\s*\[.*?\]\s*',' ',s).strip()
import importlib; _m=importlib.import_module(f'dayi{N}_akis'); akis, KAPAK, BANT = _m.akis, _m.KAPAK, getattr(_m,'BANT',f'DAYI SORUYOR #{N}')
parcalar=[]; dos=[]
os.makedirs(W,exist_ok=True)
for i,(sahne,kim,j,ek) in enumerate(akis):
    src=f'{S}/{"dayi" if kim=="d" else "usta"}.mp3'; SG=(SD if kim=="d" else SU); a,b=SG[j[0]][0],SG[j[-1]][1]; g=sum(((GD if kim=="d" else GU)[q] for q in j),[])
    satir=' '.join((LD if kim=="d" else LU)[q] for q in j)
    if sahne=="mkopru" and os.path.exists(f'{S}/ek/usta_zaman.json'):  # fiyatlı mibzer cümlesi (kullanıcı isteği 11.12)
        src=f'{S}/ek/usta.mp3'; satir=satirlar(f'{S}/ek/usta_prompt.txt')[0]
        g=el_ses.kelime_zamanlari(f'{S}/ek/usta_zaman.json'); assert [w for w,_,_ in g]==satir.split(), g
        ed=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout)
        a=max(0,g[0][1]-0.05); b=round(min(ed,g[-1][2]+0.25),3)
    on=.25 if i==0 else .15; son={"tepki":.5,"ozsahne":(1.9 if ek.get("tip")=="cagri" else .35),"mkapanis":1.4,"skaydet":.4,"mimza":1.6,"dkapanis":.6,"c4son":2.2,"mrayet":1.0,"mrisik":.9,"mrelli":.9,"mrdua":.7,"mrhuzun":.6,"mrson":1.3,"c4ayet":.9,"c4dua":.7,"ybson":3.2,"ybkampanya":.6}.get(sahne,.45 if kim=="d" else .3)
    dur=round(on+(b-a)+son,3); out=f'{S}/p{i:02d}.wav'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-af',f'atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.015,afade=t=out:st={max(0,b-a-0.03):.3f}:d=0.03,adelay={int(on*1000)}:all=1,apad=whole_dur={dur}','-ac','1','-ar','48000',out],check=True)
    kel=[w for w in g if not w[0].startswith('[')]
    metin=temiz(satir)
    for oku,yaz in OKUNUS:  # okunuş -> altyazı ("Çe Ka Se'yi" -> "ÇKS'yi", "İki bin dokuzdan" -> "2009'dan")
        o=oku.split(); n=len(o); q=0
        while q<=len(kel)-n:
            if all(kel[q+r][0]==o[r] for r in range(n-1)) and kel[q+n-1][0].startswith(o[-1]): kel[q:q+n]=[(yaz+kel[q+n-1][0][len(o[-1]):],kel[q][1],kel[q+n-1][2])]
            q+=1
        metin=metin.replace(oku,yaz)
    assert len(kel)==len(metin.split()),(kel,metin)
    if ek.get('_geri'):  # birlikte geri sayım: iki ses üst üste, eşit aralıkla
        q=ek.pop('_geri'); ara=1.15; ts=[on+r*ara for r in range(len(q))]; dur=round(on+len(q)*ara+2.1,3); gir=[]; fl=[]; et=[]
        for nm,SS,GG in (('dayi',SD,GD),('usta',SU,GU)):
            gir+=['-i',f'{S}/{nm}.mp3']
            for r,x in enumerate(q):
                w=[z for z in GG[x] if not z[0].startswith('[')]; b0,b1=max(SS[x][0],w[0][1]-.05),min(SS[x][1],w[-1][2]+.25); e=f'{nm[0]}{r}'
                fl.append(f"[{0 if nm=='dayi' else 1}]atrim={b0}:{b1},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.01,afade=t=out:st={max(0,b1-b0-.05):.3f}:d=0.05,volume=0.85,adelay={int(ts[r]*1000)}:all=1[{e}]"); et.append(f'[{e}]')
        subprocess.run(['ffmpeg','-y','-loglevel','error',*gir,'-filter_complex',';'.join(fl)+';'+''.join(et)+f'amix=inputs={len(et)}:normalize=0,apad=whole_dur={dur}','-ac','1','-ar','48000','-t',str(dur),out],check=True)
        parcalar.append(dict(sahne=sahne,konusan="ikisi",metin=metin,sure=dur,kelime_t=[round(x,3) for x in ts],konusma=[[round(x,3),round(x+.6,3)] for x in ts],_say=[*ts,on+len(q)*ara],**ek)); dos.append(out)
        print(f"{i:2d} {sahne:9s} birlikte {dur:5.2f}"); continue
    kt=[round(max(0,on+s-a-0.04),3) for _,s,_ in kel]
    kon=[]
    for _,s,e in kel:
        s0=round(on+s-a,3); s1=round(on+min(e,b)-a,3)
        if kon and s0-kon[-1][1]<0.3: kon[-1][1]=s1
        else: kon.append([s0,s1])
    if ek.get("slaytlar"):  # slayt başlangıcı kelimeyle verilebilir (ör. "merdanelisi")
        ek["slaytlar"]=[[x[0],x[1],x[2],(next(kt[q]-.15 for q,w in enumerate(kel) if w[0].lower().startswith(x[3])) if isinstance(x[3],str) else x[3])] for x in ek["slaytlar"]]
    parcalar.append(dict(sahne=sahne,konusan="dayi" if kim=="d" else "usta",metin=metin,sure=dur,kelime_t=kt,konusma=kon,**ek)); dos.append(out)
    print(f"{i:2d} {sahne:9s} {a:6.2f}-{b:6.2f} {dur:5.2f} | {kel[0][0]} … {kel[-1][0]}")
open(f'{S}/liste.txt','w').write(''.join(f"file '{f}'\n" for f in dos))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{S}/liste.txt','-c','pcm_s16le',f'{S}/birlesik.wav'],check=True)
sen={"bant":BANT,"marka":getattr(_m,"MARKA",True),"kapak":KAPAK,"parcalar":parcalar}
json.dump(sen,open(f'{W}/senaryo.json','w'),ensure_ascii=False,indent=1)
print('toplam',round(sum(p['sure'] for p in parcalar),2))
# kesim noktalarında ses düzeyi
for nm,SG in (("dayi",SD),("usta",SU)):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'{S}/{nm}.mp3','-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout
    A=array.array('h',raw)
    def db(t):
        i=int(t*8000); seg=A[max(0,i-80):i+80]; return 20*math.log10(max(1,math.sqrt(sum(x*x for x in seg)/max(1,len(seg))))/32768)
    print(nm,'kesimler dB:',[f"{s[1]:.2f}:{db(s[1]):.0f}" for s in SG[:-1]])
