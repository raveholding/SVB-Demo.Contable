#!/usr/bin/env python3
"""V27.45 · inyecta tools/vb_capa.js al final del index.html (después del arranque). Idempotente.
Uso: python3 tools/vb_capa.py index.html   (correrlo después de fuente/inyectar.py)"""
import sys,os
p=sys.argv[1];s=open(p,encoding='utf8').read()
js=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'vb_capa.js'),encoding='utf8').read()
a='<script id="vb-capa">'
if a in s:
    i=s.find(a);j=s.find('</script>',i)+9;s=s[:i]+s[j:]
i=s.rfind('</body>');assert i>0
s=s[:i]+a+js+'</script>\n'+s[i:]
# V27.49 · la primera visita abre con los 6 clientes de ejemplo (para mostrar el sistema completo); «Empezar en limpio» sigue disponible
_o=" if(boot==='ejemplo'){trimEjemplo();save(true)}else{wipeAll();LOGA.length=0}}"
_n=" if(boot==='limpio'){wipeAll();LOGA.length=0}else{trimEjemplo();save(true)}}"
if _o in s: s=s.replace(_o,_n,1)
elif _n not in s: print('AVISO: no se encontró el arranque de datos')
open(p,'w',encoding='utf8').write(s);print('vb_capa ok',len(s))
