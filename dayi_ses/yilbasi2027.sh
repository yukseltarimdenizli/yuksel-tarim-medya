# 31.12.2026 Yılbaşı Özel sesleri (v4 Turbo)
set -e
for k in dayi usta; do python3 motor/el_ses.py dayi_ses/yilbasi2027/${k}_prompt.txt $k dayi_ses/yilbasi2027; done
