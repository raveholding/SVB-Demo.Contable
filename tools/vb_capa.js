/* ===== V27.45 · Estética Vincular Business en la demo del Estudio contable =====
   · «¿Qué querés hacer?» arriba de Inicio con botones grandes para el día a día del estudio.
   · Al cargar los datos de ejemplo, la sesión sigue abierta y vuelve a Inicio (antes caía en el sitio público).
   Sólo presentación: no cambia datos ni cálculos. */
(function(){
if(typeof ACT!=='object'||typeof V!=='object')return;
const st=document.createElement('style');st.textContent=`
#qa-box{margin:0 0 16px}#qa-box h2{font-size:1.02rem;margin:0 0 10px}
#qa-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}
#qa-grid button{display:flex;align-items:center;gap:10px;min-height:74px;padding:12px 14px;border-radius:16px;border:1px solid var(--line,rgba(255,255,255,.12));background:var(--card,var(--panel,rgba(255,255,255,.04)));color:inherit;font:700 1rem/1.2 inherit;text-align:left;cursor:pointer;box-shadow:0 4px 14px rgba(0,0,0,.12);transition:transform .08s,border-color .15s}
#qa-grid button:hover,#qa-grid button:focus-visible{border-color:var(--acc,var(--gold,#d4a72c))}#qa-grid button:active{transform:scale(.97)}
#qa-grid button .qi{font-size:1.85rem;line-height:1;flex:none}#qa-grid button small{display:block;font-weight:500;font-size:.78rem;opacity:.7;margin-top:2px}
#qa-grid button.pri{background:linear-gradient(135deg,var(--acc,var(--gold,#d4a72c)),color-mix(in srgb,var(--acc,var(--gold,#d4a72c)) 70%,#fff));color:#141007;border-color:transparent}
@media(max-width:600px){#qa-grid{grid-template-columns:repeat(2,minmax(0,1fr))}#qa-grid button{min-width:0;padding:10px;font-size:.96rem}#qa-grid button>span:last-child{min-width:0;overflow-wrap:anywhere}#qa-grid button.pri{grid-column:1/-1;min-height:80px;font-size:1.12rem}}`;
document.head.appendChild(st);
const E=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function qa(){const adm=S.role==='admin';const n=(typeof CL!=='undefined'&&CL.length)||0;
 const L=[['clinew','','➕','Nuevo cliente','Con su CUIT o clave fiscal','pri'],
  ['go','bandeja','📥','Bandeja de entrada','Domicilio Fiscal y alertas'],
  ['go','agenda','🗓️','Vencimientos','Esta semana, por CUIT'],
  ['go','ventas','🧾','Cargar comprobantes','Ventas y compras de cada cliente'],
  ['go','recat','📈','Recategorización','Quién se pasa del tope'],
  ['go','sctc','🏛️','Deudas en ARCA','Con intereses al día'],
  adm&&['go','hon','💳','Honorarios','Cobranzas del estudio'],
  ['go','asistente','✨','Asistente de IA','Preguntale por tu cartera']].filter(Boolean);
 if(!n)L.splice(1,0,['ejemplo','','🧪','Ver con datos de ejemplo','6 clientes completos']);
 return '<section id="qa-box" aria-label="Accesos rápidos"><h2>¿Qué querés hacer?</h2><div id="qa-grid">'+L.map(([a,v,ic,t,d,c])=>'<button type="button" class="'+(c||'')+'" data-act="'+a+'"'+(v?' data-v="'+v+'"':'')+'><span class="qi" aria-hidden="true">'+ic+'</span><span>'+E(t)+'<small>'+E(d)+'</small></span></button>').join('')+'</div></section>';}
function paint(){try{if(!S.role||S.view!=='inicio')return;const v=document.getElementById('view');if(!v||v.querySelector('#qa-box'))return;
 const h=v.querySelector('h1,h2');let blk=h;while(blk&&blk.parentElement&&blk.parentElement!==v)blk=blk.parentElement;
 const d=document.createElement('div');d.innerHTML=qa();const box=d.firstChild;if(blk&&blk.parentElement===v)blk.after(box);else v.prepend(box);}catch(e){console.warn(e);}}
if(typeof render==='function'){const _r=render;render=function(){const x=_r.apply(this,arguments);paint();return x;};}
/* cargar los ejemplos sin perder la sesión */
if(typeof ACT.ejemplo2==='function'){const _e=ACT.ejemplo2;ACT.ejemplo2=function(){try{if(S.role)localStorage.setItem('svb_relog',S.role);}catch(e){}return _e.apply(this,arguments);};}
try{const r=localStorage.getItem('svb_relog');if(r){localStorage.removeItem('svb_relog');history.replaceState(null,'',location.pathname+'#inicio');document.body.classList.remove('pub');ACT.loginas({r});}}catch(e){console.warn(e);}
try{if(S.role&&S.view==='inicio'&&typeof render==='function')render();}catch(e){}
})();
