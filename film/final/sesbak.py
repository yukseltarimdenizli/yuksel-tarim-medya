import wave,numpy as np,subprocess
F='/mnt/user-data/outputs/'
def o(p,c): subprocess.run(['ffmpeg','-v','error','-y','-i',F+p,'-vn','-ac','1','-ar','44100',c]); h=wave.open(c); return np.frombuffer(h.readframes(h.getnframes()),np.int16)/32768
a=o('Film - biten kısım.mp4','/tmp/f.wav'); b=o('Yuksel reklam filmi - kaba.mp4','/tmp/e.wav'); r=lambda x,s:round(20*np.log10(np.sqrt((x[int(s*44100):int((s+1)*44100)]**2).mean())+1e-9),1)
print('sn yeni eski',[(s,r(a,s),r(b,s)) for s in range(0,38)]); print('tepe',abs(a).max())
print(subprocess.run(['ffmpeg','-hide_banner','-i',F+'Film - biten kısım.mp4','-af','ebur128=framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr[-420:])
