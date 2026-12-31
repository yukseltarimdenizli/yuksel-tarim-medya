import subprocess,yazan
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','720x1280','-r','30','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','yaz_s.mp4'],stdin=subprocess.PIPE)
for n in range(210): p.stdin.write(yazan.ciz(n/30).tobytes())
p.stdin.close(); print(p.wait())
