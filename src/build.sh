#!/bin/sh
# 把 data.json、shift.json、tw.json、world.json 嵌進 template.html，產生單一檔案 ../web/index.html
cd "$(dirname "$0")" || exit 1
python3 - <<'P'
r=lambda f:open(f,encoding='utf-8').read()
t=r('template.html').replace('/*DATA*/',r('data.json')).replace('/*MV*/',r('shift.json')).replace('/*TW*/',r('tw.json')).replace('/*WC*/',r('world.json'))
open('../web/index.html','w',encoding='utf-8',newline='\n').write(t)
P
