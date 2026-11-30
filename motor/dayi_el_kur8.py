import json, re, subprocess, sys, os
FIYAT=int(os.environ.get('FIYAT','65000'))
sys.path.insert(0,'/home/claude/yuksel-tarim-medya/motor'); import el_ses
W='/tmp/is/dayi8'; S='/home/claude/yuksel-tarim-medya/dayi_ses/8'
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
 ("sdayi8","d",[0,1],{"balon":["Yemlik tertemiz,","ama [süt] yerinde sayıyor! 🤔"],"kanca":"4 fayda · sonuncusu şart 👇"}),
 ("mbayi","u",[0,1,2],{}),
 ("siskembe","u",[3,4],{}),
 ("tepki","d",[2],{"balon":["Hayvanın karnı rahat,","benim de [uykum] rahat! 😄"]}),
 ("sogun","u",[5,6],{}),
 ("skaydet","u",[7],{}),
 ("sverim","u",[8,9],{}),
 ("tepki","d",[3],{"balon":["Süt artarsa","[kaymağı] benim! 😄"]}),
 ("smadde","u",[10,11,12],{"baslik":"4. TEK BAŞINA YETMEZ","renk":"#b8860b","maddeler":[["⚠️","Makine tek başına mucize yapmaz","makine","uyari"],["🩺","Rasyon: veteriner / zooteknist","rasyonu","ok"],["⚖️","Her yemi tartarak koy","her","ok"],["💧","Silaj nemi değişince oranı ayarla","silajın","ok"],["⏱️","Karıştırmayı uzatma","karıştırmayı","uyari"]]}),
 ("molcu","u",[13,14],{"ust":"SIFIR İZELMAK YEM KARMA","kucuk":"2,5 m³","buyuk":"20 m³","alt":"Her ölçü Yüksel Tarım'da","not_":"Sürünüze uygun ölçüyü birlikte seçelim 📞","tel":True}),
 ("mvitrin","u",[15],{"baslik":"YEM KARMA ÇEŞİTLERİ","alt":"Dikey · Yatay · Tek / Çift helezon · Kantarlı","sifir":[["/home/claude/yuksel-tarim-medya/dayi_ses/8/foto/s_2_5.jpg","2,5 m³ Dikey"],["/home/claude/yuksel-tarim-medya/dayi_ses/8/foto/s_6.jpg","6 m³ Çift Helezon"],["/home/claude/yuksel-tarim-medya/dayi_ses/8/foto/s_8.jpg","8 m³ Dikey Kantarlı"]],"ikinci":[["/home/claude/yuksel-tarim-medya/dayi_ses/8/foto/e_4.jpg","4 m³ Çift Helezon"],["/home/claude/yuksel-tarim-medya/dayi_ses/8/foto/e_5.jpg","5 m³ Dikey Kantarlı"],["/home/claude/yuksel-tarim-medya/dayi_ses/8/foto/e_6.jpg","6 m³ Tek Helezon"]],"perk":"🏦 Sıfırda 5 yıl kredi · 💳 Taksit · 🔄 Takas"}),
 ("mimza","u",[16,17],{}),
 ("mkapanis","d",[4],{"soru1":"Siz yemi nasıl veriyorsunuz?","soru2":"Elle mi, makineyle mi?"}),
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
sen={"bant":"DAYI SORUYOR #8","marka":True,"kapak":{"ust":"DAYI SORUYOR #8","baslik":"İnek doyuyor ama [süt artmıyor!]","alt":"Sebebi yemlikte 👇","sure":0.2},"parcalar":parcalar}
json.dump(sen,open(f'{W}/senaryo.json','w'),ensure_ascii=False,indent=1)
print('toplam',round(sum(p['sure'] for p in parcalar),2))
# kesim noktalarında ses düzeyi
for nm,SG in (("dayi",SD),("usta",SU)):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'{S}/{nm}.mp3','-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout
    A=array.array('h',raw)
    def db(t):
        i=int(t*8000); seg=A[max(0,i-80):i+80]; return 20*math.log10(max(1,math.sqrt(sum(x*x for x in seg)/max(1,len(seg))))/32768)
    print(nm,'kesimler dB:',[f"{s[1]:.2f}:{db(s[1]):.0f}" for s in SG[:-1]])
