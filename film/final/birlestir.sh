cd /home/claude/film/final
G="format=gbrp,curves=master='0/0 .25/.225 .6/.63 .85/.885 1/1',colorbalance=rm=.025:bm=-.02:rh=.015:bh=-.02,vignette=PI/11,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"; C="-color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:v libx264 -crf 14 -preset veryfast"
O="/mnt/user-data/outputs/2 - Yüksel evladım.mp4"; F="/mnt/user-data/outputs/Film - ilk 11 saniye.mp4"
ffmpeg -v error -y -f concat -safe 0 -i l.txt -i ses2.wav -vf "$G" $C -t 6 -af loudnorm=I=-15:TP=-1.5 -ar 44100 -c:a aac -b:a 192k -movflags +faststart "$O"
ffmpeg -v error -y -framerate 30 -i tam/%04d.jpg -f concat -safe 0 -i l.txt -i ses1.wav -i ses2.wav -filter_complex "[0:v]tpad=stop_mode=clone:stop_duration=0.3,format=yuv420p,setsar=1,fps=30,settb=1/30[x];[1:v]format=yuv420p,setsar=1,fps=30,settb=1/30[y];[x][y]xfade=fade:duration=0.3:offset=5,$G[v];[2:a]atrim=0:5.6[p];[3:a]adelay=5000[q];[p][q]amix=2:normalize=0:duration=longest,loudnorm=I=-15:TP=-1.5[a]" -map "[v]" -map "[a]" $C -t 11 -ar 44100 -c:a aac -b:a 192k -movflags +faststart "$F"
ffprobe -v error -count_packets -show_entries stream=codec_name,nb_read_packets,duration -of csv=p=0 "$F"; ls -la "$F" "$O"
