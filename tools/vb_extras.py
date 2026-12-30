#!/usr/bin/env python3
"""Funciones de Vincular Business 1.0 (calendario, calculadora, informes, avisos, voz del asistente, web a todo el ancho). Va último.
El .js se genera con <AlmacenRAVE>/tools/ong/armar-extras.py contable tools/vb_extras.js · Uso: python3 tools/vb_extras.py index.html (idempotente)"""
import sys,os,re
p=sys.argv[1];s=open(p,encoding='utf8').read()
js=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'vb_extras.js'),encoding='utf8').read().replace('</script','<\\/script')
s=re.sub(r'<script id="vb-extras">.*?</script>\n?','',s,flags=re.S)
# acceso: al pasar de la web al ingreso la barra lateral de la demo queda fija y a la vista
i=s.rfind('</body>');s=s[:i]+'<script id="vb-extras">'+js+'</script>\n'+s[i:]
open(p,'w',encoding='utf8').write(s);print('vb_extras ok',len(s))
