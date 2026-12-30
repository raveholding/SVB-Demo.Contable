"""Vincular Business 1.0 · calendario, calculadora, informes, avisos, voz e ingreso en Estudio Contable. Uso: python3 t/e2e_extras_1230.py"""
import os
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));fallas=[]
def chk(c,n,x=''):
    print(('ok    ' if c else 'FALLA ')+n,'' if c else x);c or fallas.append(n)
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for w in(1366,390):
        p=b.new_page(viewport={'width':w,'height':850});er=[];p.on('pageerror',lambda e:er.append(str(e)[:200]));W=lambda t=300:p.wait_for_timeout(t);ev=p.evaluate;U='file://'+R+'/index.html'
        F=lambda n:p.screenshot(path='/tmp/kt-%d-%s.png'%(w,n));des=lambda n:chk(ev("document.documentElement.scrollWidth-innerWidth")<=2,'sin desborde: '+n,ev("document.documentElement.scrollWidth-innerWidth"));go=lambda v:(ev("v=>go(v)",v),W())
        p.goto(U);W(900);des('web');F('web');chk(p.locator('#vbxBtn').count()==0,'en la web no aparece el calendario')
        p.click('.vbx-ent');W();chk(p.locator('#login [data-r=admin]').is_visible(),'«Entrar al sistema» muestra el ingreso');F('log');p.click('#login [data-r=admin]');W(600);chk(ev("S.view")=='inicio','entra a Inicio');F('ini');des('inicio')
        chk(p.locator('#vbxBtn').count()==1,'calendario arriba');chk(p.locator('#vbxCalc').count()==(1 if w>900 else 0),'calculadora arriba')
        p.keyboard.press('Alt+a');W();t=p.inner_text('#vbxCal');chk('extractos' in t and 'atrasado' in t.lower(),'recordatorios de ejemplo',t);F('cal')
        chk(ev("vbExtras.junta('2026-01-01','2027-12-31').some(e=>e.ty==='imp')"),'muestra vencimientos de ARCA');chk(ev("vbExtras.junta('2026-01-01','2027-12-31').filter(e=>e.ty==='turno').length===APPT.length"),'muestra los turnos')
        p.click('#vbxCal [data-nu]');p.fill('#vx-t','Prueba contable');p.fill('#vx-h','10:30');p.click('#vbxCal form [type=submit]');W(500);p.locator('#vbxCal li',has_text='Prueba contable').locator('input').check();W(600);chk(ev("CFG.recs.some(r=>r.t==='Prueba contable'&&r.done&&r.h==='10:30')"),'guarda y marca hecho');p.keyboard.press('Escape');W()
        p.reload();W(900);ev("location.hash='acceso'");W();p.click('#login [data-r=admin]');W(500);chk(ev("CFG.recs.some(r=>r.t==='Prueba contable')"),'el recordatorio sigue al volver')
        if w>900:
            p.keyboard.press('Alt+c');W();chk(p.locator('#vbkalc').is_visible(),'Alt + C abre la calculadora');F('calc');p.keyboard.press('Alt+c');W()
        go('informes');t=p.inner_text('.vbx-i');chk('Falta cobrar' in t and 'Abono mensual' in t and 'Flores' not in t and 'Aporte' not in t,'informe de honorarios',t[:500]);des('informes');F('inf')
        tot=ev("FACT.filter(f=>f.em.slice(0,7)===iso(new Date()).slice(0,7)&&f.em<=iso(new Date())).reduce((a,f)=>a+f.imp,0)");chk(ev("n=>'$ '+Math.round(n).toLocaleString('es-AR')",tot) in p.inner_text('.vbx-i .k4'),'el total coincide',[tot,p.inner_text('.vbx-i .k4')])
        for k in('pac','usr','dia','med','prod'):p.click('[data-itab=%s]'%k);W(120);chk(p.locator('.vbx-i tbody tr').count()>0,'informe por '+k)
        p.click('[data-iper=ant]');W(150);p.locator('.vbx-i tbody tr').first.click();W();chk('Últimas facturas' in p.inner_text('.vbx-m'),'detalle');F('det');p.keyboard.press('Escape');W()
        with p.expect_download() as dl:p.click('[data-icsv]')
        chk(open(dl.value.path(),encoding='utf-8-sig').read().startswith('"Concepto";"Desde";"Hasta";"Facturas"'),'planilla')
        go('config')
        for k in('version','avisos','mods'):p.evaluate("k=>document.querySelector('.cfg-sec[data-k='+k+']').click()",k);W();k=='version' and chk('Vincular Business 1.0' in p.inner_text('#view'),'versión 1.0');F('c'+k);des('config '+k)
        ev("(()=>{const b=document.querySelector('.cfg-sec[data-k=avisos]');b.click()})()");W();p.select_option('[data-av=pos]','arriba');p.click('[data-avp]');W(350);bx=p.locator('#toast').bounding_box();chk(bx['y']<200,'avisos arriba',bx);c=ev("getComputedStyle(document.querySelector('#toast')).color");chk(c=='rgb(255, 255, 255)','el cartel se lee',c)
        chk('Sin guardar' not in p.inner_text('#view'),'no pide guardar')
        ev("(()=>{document.querySelector('.cfg-sec[data-k=mods]').click()})()");W();ev("(()=>{const i=document.querySelector('[data-vbx=calendario]');i.checked=false;i.dispatchEvent(new Event('change',{bubbles:true}))})()");W();chk(p.locator('#vbxBtn').count()==0,'se apaga el calendario');ev("CFG.x_calendario=true")
        go('asistente');chk(p.locator('#view .vbx-mic').count()==1,'micrófono en el asistente');F('asi');des('asistente')
        nav=ev("NAV.map(n=>n[0]).filter((x,i,a)=>x!=='General'&&V[x])")
        for v in nav:
            go(v)
            if ev("document.documentElement.scrollWidth-innerWidth")>2:chk(False,'desborde en '+v)
        chk(not er,'%d pantallas sin errores'%len(nav),er)
        ev("ACT.switchuser()");W();ev("showLogin()");p.click('#login [data-r=sec]');W(500);go('informes');chk(p.locator('.vbx-i .k4').count()==0,'Secretaria no ve informes');chk(p.locator('#vbxBtn').count()==1,'Secretaria tiene calendario');chk(not er,'sin errores',er);p.close()
print('FALLAS:',fallas or 'ninguna')
