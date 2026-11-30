/* V27.46 · configuración de esta demo para vb_comercio.js (datos fiscales de EJEMPLO) */
window.VBCOM_CFG={key:'contable',demo:true,
 legal:{"razon": "Estudio Contable VB", "cuit": "20-28456193-8", "iva": "IVA Responsable Inscripto", "dom": "España 640, Piso 2, A4400 Salta Capital", "wa": "+54 9 387 448-4132", "email": "vincularbusiness@gmail.com"},
 legalHere:()=>document.body.classList.contains('pub')?(document.querySelector('footer.pfoot')||true):null,legalIframes:false,
 cobros:{billetera:'Mercado Pago',source:()=>{try{return VBCOM_SCAN({t:CJ.turnos});}catch(e){return [];}},admin:()=>{try{return !!S.role&&!document.body.classList.contains('pub');}catch(e){return false;}}}
};
