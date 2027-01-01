cd /home/claude/film/final/mak; while pgrep -f "vid.py ../final/mak/ls.mp4" >/dev/null; do sleep 3; done
(python3 makfilm.py parca 1890 2010 p3.mkv; python3 makfilm.py parca 2190 2370 p5.mkv) & python3 makfilm.py parca 2010 2190 p4.mkv; wait
