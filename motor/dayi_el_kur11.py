import json, re, subprocess, sys, os
FIYAT=int(os.environ.get('FIYAT','65000'))
sys.path.insert(0,'/home/claude/yuksel-tarim-medya/motor'); import el_ses
W='/tmp/is/dayi11'; S='/home/claude/yuksel-tarim-medya/dayi_ses/11'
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
temiz=lambda s: re.sub(r'\s*\[.*?\]\s*',' ',s).strip()
akis=[
 ("rdayi","d",[0,1],{"balon":["Rotavatör dans ediyor,","ben [koşuyorum]! 😅"],"kanca":"Bıçak ters takılırsa mazot da gider 👇"}),
 ("mbayi","u",[0,1],{}),
 ("ryon","u",[2,3],{}),
 ("rdizi","u",[4,5],{}),
 ("skaydet","u",[6],{}),
 ("rasinma","u",[7,8],{}),
 ("run","u",[9,10,11],{}),
 ("tepki","d",[2],{"balon":["Bıçağı ters takmışım,","kabahati [rotavatöre] attım! 😄"]}),
 ("mmarka","u",[12],{"baslik":"ROTAVATÖRLER","alt":"Bahçe tipinden dik rotavatöre · Tüm modeller için arayın 📞","k_kelime":"beş","buyuk":["/home/claude/yuksel-tarim-medya/dayi_ses/11/foto/bahce_sabit.jpg","Bahçe Tipi Sabit Rotavatör","BAHÇE"],"kucuk":[["/home/claude/yuksel-tarim-medya/dayi_ses/11/foto/hidrolik.jpg","Hidrolik Kaydırmalı","KAYDIRMALI"],["/home/claude/yuksel-tarim-medya/dayi_ses/11/foto/dik320.jpg","3.20 Dik Rotavatör","GENİŞ"]],"perk":"🏦 5 yıl kredi · 💳 Taksit · 🔄 Takas"}),
 ("mimza","u",[13],{}),
 ("mkapanis","d",[3],{"soru1":"Siz tarlaya rotavatörü","soru2":"kaç kere çekiyorsunuz?"}),
]
parcalar=[]; dos=[]
os.makedirs(W,exist_ok=True)
for i,(sahne,kim,j,ek) in enumerate(akis):
    src=f'{S}/{"dayi" if kim=="d" else "usta"}.mp3'; SG=(SD if kim=="d" else SU); a,b=SG[j[0]][0],SG[j[-1]][1]; g=sum(((GD if kim=="d" else GU)[q] for q in j),[])
    satir=' '.join((LD if kim=="d" else LU)[q] for q in j)
    on=.25 if i==0 else .15; son={"tepki":.5,"mkapanis":1.4,"skaydet":.4,"mimza":.6}.get(sahne,.45 if kim=="d" else .3)
    dur=round(on+(b-a)+son,3); out=f'{S}/p{i:02d}.wav'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-af',f'atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.015,afade=t=out:st={max(0,b-a-0.03):.3f}:d=0.03,adelay={int(on*1000)}:all=1,apad=whole_dur={dur}','-ac','1','-ar','48000',out],check=True)
    kel=[w for w in g if not w[0].startswith('[')]
    metin=temiz(satir); assert len(kel)==len(metin.split())
    kt=[round(max(0,on+s-a-0.04),3) for _,s,_ in kel]
    kon=[]
    for _,s,e in kel:
        s0=round(on+s-a,3); s1=round(on+min(e,b)-a,3)
        if kon and s0-kon[-1][1]<0.3: kon[-1][1]=s1
        else: kon.append([s0,s1])
    parcalar.append(dict(sahne=sahne,konusan="dayi" if kim=="d" else "usta",metin=metin,sure=dur,kelime_t=kt,konusma=kon,**ek)); dos.append(out)
    print(f"{i:2d} {sahne:9s} {a:6.2f}-{b:6.2f} {dur:5.2f} | {kel[0][0]} … {kel[-1][0]}")
open(f'{S}/liste.txt','w').write(''.join(f"file '{f}'\n" for f in dos))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{S}/liste.txt','-c','pcm_s16le',f'{S}/birlesik.wav'],check=True)
sen={"bant":"DAYI SORUYOR #11","marka":True,"kapak":{"ust":"DAYI SORUYOR #11","gorsel":"rotor","baslik":"Rotavatör bıçağı [ters mi?]","alt":"Ters bıçak makineyi zıplatır 👇","sure":0.2},"parcalar":parcalar}
json.dump(sen,open(f'{W}/senaryo.json','w'),ensure_ascii=False,indent=1)
print('toplam',round(sum(p['sure'] for p in parcalar),2))
# kesim noktalarında ses düzeyi
for nm,SG in (("dayi",SD),("usta",SU)):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'{S}/{nm}.mp3','-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout
    A=array.array('h',raw)
    def db(t):
        i=int(t*8000); seg=A[max(0,i-80):i+80]; return 20*math.log10(max(1,math.sqrt(sum(x*x for x in seg)/max(1,len(seg))))/32768)
    print(nm,'kesimler dB:',[f"{s[1]:.2f}:{db(s[1]):.0f}" for s in SG[:-1]])
