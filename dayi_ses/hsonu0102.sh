# 02.01.2027 hafta sonu Dayı sesleri (v4 Turbo)
set -e
for k in dayi usta; do python3 motor/el_ses.py dayi_ses/hsonu0102/${k}_prompt.txt $k dayi_ses/hsonu0102; done
