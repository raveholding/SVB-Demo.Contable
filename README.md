# Sistema VB · Estudio contable (demo)

Demo HTML5 de un sistema para estudios contables, organizado como una **cartera de clientes con la ficha de cada uno**. Funciona en un solo archivo, sin instalar nada, y guarda los datos en el navegador.

## Cómo se usa

- **Entrar:** como Administrador (acceso completo) o Secretaria (carga de comprobantes, retenciones, datos de ARCA, agenda y cobranzas; sin liquidaciones, declaraciones juradas ni configuración).
- **Datos:** arranca vacío, listo para cargar la cartera real (a mano, importando Excel o CSV, o con la clave fiscal de cada cliente). Con **"Cargar datos de ejemplo"** se ven 6 clientes completos de distintos tipos: dos monotributistas, un responsable inscripto, dos sociedades (una con empleados y otra agropecuaria con inversiones) y una persona humana con inversiones. Desde Configuración → Datos se puede volver a empezar en limpio. Lo que se carga queda guardado en el navegador; hay copia de seguridad (descargar y restaurar).

## Cobros, legales de la web y venta fraccionada (30/11/2026)
- **Aviso de transferencias:** cuando una venta o cobro entra por transferencia o QR, el sistema confirma **por voz** y con **notificación** que la plata ya impactó (botón «💸 Cobros» con el historial, voz y notificaciones activables y «Simular transferencia»). En la demo la acreditación es simulada; en el sistema del cliente se conecta con su cuenta de Mercado Pago u otra billetera.
- **Pie de la web:** razón social, CUIT, condición frente al IVA, domicilio y contacto, con el **QR de Data Fiscal (F. 960/D de ARCA)** y el **botón de arrepentimiento** (Res. 424/2020): sin registrarse, entrega un código de identificación al instante y el pedido aparece en «💸 Cobros → Arrepentimientos». Los datos fiscales son de ejemplo.
- Módulo común en `tools/vb_comercio.js` con la configuración `tools/vb_comercio_cfg.js`; se aplica con `python3 tools/vb_comercio.py index.html` (incluido en el armado).

## Estética Vincular Business (29/11/2026)
- **«¿Qué querés hacer?»** arriba de Inicio: Nuevo cliente, Bandeja de entrada, Vencimientos, Cargar comprobantes, Recategorización, Deudas en ARCA, Honorarios y Asistente de IA (con la cartera vacía, también «Ver con datos de ejemplo»).
- Al cargar los datos de ejemplo la sesión sigue abierta y vuelve a Inicio (antes caía en el sitio público).
- Capa en `tools/vb_capa.js` (se inyecta con `python3 tools/vb_capa.py index.html`, después de `fuente/inyectar.py`).

## Cartera

Inicio, bandeja de entrada (Domicilio Fiscal Electrónico, vencimientos, credenciales y alertas), agenda de vencimientos por terminación de CUIT con tareas del estudio, y listas separadas de **monotributistas, responsables inscriptos, sociedades y personas humanas**, con filtros (tope ≥ 75 %, categorías D–H, con deuda, DDJJ pendientes) y exportación a Excel. Además: IVA de la cartera, avance del mes, honorarios y cobranzas, reportes mensuales con la marca del estudio y API para empresas.

## Ficha de cada cliente

- **Resumen** con condición fiscal, deuda, CCMA, vencimientos, DDJJ pendientes, Domicilio Fiscal y ventas y compras de 12 meses.
- **Comprobantes:** ventas (emitidos) y compras (recibidos) con el tipo de factura, número, contraparte e importes a la vista. Carga manual completa (tipo, punto de venta, número, fecha, contraparte, condición de IVA, actividad, tipo de IVA, imputación, tipo de gasto, CAE/CAI y todos los importes: neto, alícuota, no gravado, exento, percepciones de IVA, IIBB, actividades varias y Ganancias, impuestos internos, combustibles y otros). Valida CUIT, duplicados, CAE y reglas de facturación (monotributo solo C, consumidor final B). Cada comprobante genera su asiento; editar o eliminar deja asiento de anulación. Importación del archivo de "Mis Comprobantes" de ARCA (Excel o CSV) y exportación a Excel con hojas Emitidos y Recibidos. Carga con foto (IA).
- **Impuestos:** liquidación de IVA con el detalle desplegable de cada renglón y traslado automático del saldo técnico y del saldo de libre disponibilidad, Ingresos Brutos (local o Convenio Multilateral), Ganancias, Monotributo (tope y recategorización), retenciones y percepciones, y declaraciones juradas simuladas con acuse y VEP.
- **Datos de ARCA:** CCMA, Domicilio Fiscal Electrónico por tema, liquidaciones de hacienda, Mis Comprobantes, Portal IVA (Libro IVA Digital), Sistema de Cuentas Tributarias (vencimientos, DDJJ pendientes y deudas con intereses) y Sistema Registral.
- **Herramientas:** contabilidad (libro diario, estados contables, ajuste por inflación), papeles de trabajo, documentos, reporte mensual y vista del cliente.

## Datos de ARCA de toda la cartera (sincronización diaria)

Cada pantalla muestra cuándo se sincronizó con ARCA y tiene "Sincronizar ahora". Los clientes sin clave fiscal delegada aparecen marcados.

- **Alta de cliente con clave fiscal:** con datos de ejemplo, al agregar un cliente con su clave fiscal se hace la primera sincronización con ARCA (simulada) y la ficha se completa con comprobantes de 12 meses, Domicilio Fiscal Electrónico, cuentas tributarias y CCMA. Desde la ficha se puede volver a sincronizar en cualquier momento. En el modo con tus datos no se inventa nada.

- **Deudas y vencimientos:** Sistema de Cuentas Tributarias de cada cliente, con deuda e intereses, DDJJ pendientes y próximo vencimiento.
- **Notificaciones:** alertas del Domicilio Fiscal Electrónico de toda la cartera en la bandeja de entrada.
- **Mis Comprobantes:** emitidos y recibidos de toda la cartera, con filtros y exportación a Excel.
- **Libro IVA Digital:** qué período presentó cada cliente, cuándo, y con qué débito y crédito fiscal.
- **CCMA:** saldo deudor o a favor de cada monotributista y autónomo.
- **Recategorización:** facturación de 12 meses frente al tope de cada categoría, con la proyección a la próxima recategorización.
- **Agenda:** vencimientos con los CUIT que alcanza cada uno, y tareas con responsable, tags y estado.
- **Reportes con tu marca:** llevan el logo y el nombre del estudio.

## API REST y servidor MCP (solo lectura)

Desde *API REST y MCP* se crean claves por sistema, se prueban los 13 endpoints con los datos de la cartera, se configuran webhooks y se descarga `datos-estudio.json`. La carpeta [`servidor/`](servidor/) trae `vb-api.mjs`, que corre con Node.js 18 y no necesita dependencias:

- Sirve esos datos por API REST, con clave `Bearer` y especificación OpenAPI.
- Funciona como servidor MCP, por consola (para Claude Desktop) o por HTTP, con 10 herramientas de solo lectura.

## Asistente de IA

Responde en castellano preguntas sobre deudas, vencimientos, facturación, Libro IVA, CCMA, recategorización y notificaciones. Funciona dentro del sistema, desde el menú o desde el botón flotante.

- Debajo de cada respuesta muestra las consultas a la API que usó.
- No modifica nada ni opera ante ARCA.
- Para preguntas libres, se puede conectar Claude u otro asistente compatible con MCP al servidor MCP.

## Todas las funciones del pedido original

Siguen en el menú: panel general, fichas de clientes, calendario de vencimientos, turnos y tablero, ventas y compras, impuestos, papeles de trabajo, contabilidad, sueldos, conciliación bancaria, documentos, carga de facturas con IA, e-commerce, inversiones en bolsa (mercado en vivo, cartera y órdenes, perfil del inversor), honorarios, portal del cliente, sitio público y exportaciones. Vienen activadas; cada módulo se puede apagar en Configuración → Módulos.

## Qué funciona con datos reales

- **Importación de "Mis Comprobantes" de ARCA** (CSV o Excel tal como se descargan, incluido el formato con columnas por alícuota): reconoce las columnas, convierte moneda, valida, saltea repetidos y genera el asiento.
- **Cálculos sobre esos datos:** liquidación de IVA, Libro IVA, Ingresos Brutos, Ganancias, tope y recategorización de monotributo, contabilidad y reportes.
- **Libro IVA Digital:** genera los 4 archivos con el diseño de registro oficial de ARCA (ventas 266, alícuotas de ventas 62, compras 325 y alícuotas de compras 84 caracteres por renglón).
- **Monotributo:** escalas y cuotas oficiales de ARCA vigentes desde agosto de 2026, con cuota distinta para servicios y para venta de bienes.
- **Vencimientos:** cronograma de ARCA 2026 por terminación de CUIT (IVA, autónomos, F.931, anticipos de Ganancias y Bienes Personales, monotributo) con los feriados nacionales.
- **Validaciones:** dígito verificador del CUIT y reglas de facturación.

## Conexión real con ARCA (Afip SDK)

En **Configuración → Conexión con ARCA** (o en el aviso de Inicio) se pega la clave de acceso de Afip SDK. Después, en la ficha de cada cliente, **Sincronizar con ARCA** pide la clave fiscal (la guarda solo en ese navegador) y trae de verdad, en modo solo lectura:

- **Mis Comprobantes** emitidos y recibidos de los últimos 12 meses, que alimentan IVA, Libro IVA Digital, tope de monotributo, contabilidad y reportes;
- **Domicilio Fiscal Electrónico**, con las comunicaciones en la bandeja de entrada;
- **Información de Monotributo**, con la categoría vigente.

La clave de acceso y las claves fiscales no se guardan en las copias de seguridad, ni en la API, ni en el repositorio. Si el navegador no puede llegar a Afip SDK, se usa el servidor de `servidor/` (`node vb-api.mjs …`) y en *URL de la API* se pone `http://localhost:8787/afipsdk`.

## Facturación electrónica propia (sv.arca.sdk, sin Afip SDK)

El módulo **E-commerce y facturación** puede emitir las facturas con **CAE real** usando tu propio certificado de ARCA, sin pasar por Afip SDK. Lo hace [`sv.arca.sdk`](https://github.com/raveholding/SVBARCA) (WSAA + WSFEv1) a través del servidor de `servidor/`, que expone `GET /arca/estado` y `POST /arca/emitir` con clave `Bearer`.

**Qué cubre y qué no.** Con un certificado propio se accede a los web services oficiales: emitir facturas A, B y C con CAE. **No** trae Mis Comprobantes, el Domicilio Fiscal Electrónico ni la información de Monotributo: eso sigue haciéndose con Afip SDK y la clave fiscal de cada cliente (sección anterior).

**Cómo probarlo (siempre primero en homologación):**

1. En el repo de sv.arca.sdk: `npm install && npm run build`. Generar el certificado de homologación (`examples/generar-csr.ts`) y asociar el servicio `wsfe` en ARCA (WSASS).
2. Crear un `.env` **fuera del repositorio** con `ARCA_AMBIENTE=homologacion`, `ARCA_CUIT`, `ARCA_CERT_PEM_B64`, `ARCA_KEY_PEM_B64`, `ARCA_KEY_PASSPHRASE`, `ARCA_ENCRYPTION_KEY`, y además `SV_ARCA_SDK` (carpeta del repo del SDK) y `ARCA_PTO_VTA` (punto de venta Web Service).
3. Iniciar el servidor (Node 20.6 o superior): `VB_API_KEY=una-clave node --env-file=/ruta/.env servidor/vb-api.mjs`.
4. En la demo: *E-commerce y facturación* → **Conectar ARCA propio** → URL `http://localhost:8787` y esa clave → **Probar conexión** (muestra el ambiente, el CUIT, el vencimiento del certificado y si responden los servidores de ARCA).
5. Cada **Facturar** pide el CAE real. Si el servidor está caído o ARCA no responde, el pedido queda pendiente: nunca se inventa un CAE. Reintentar el mismo pedido no duplica la factura.

El certificado y la clave privada viven solo en el servidor. En el navegador se guardan únicamente la URL y la clave del servidor. En homologación los comprobantes no tienen validez fiscal. Sin conexión configurada, el módulo sigue en modo simulado.

## Qué es simulado

Con los datos de ejemplo, la sincronización con ARCA es simulada, y la emisión de facturas del e-commerce también hasta que se conecta ARCA propio. También lo son el Sistema de Cuentas Tributarias y la CCMA (Afip SDK tiene automatizaciones para ambos que se pueden sumar), la lectura con IA, las presentaciones de declaraciones juradas, los VEP, Interbanking y las plataformas de e-commerce. La tasa de interés resarcitorio y las alícuotas de Ingresos Brutos y tasas municipales son valores editables.

Desarrollado por **Vincular Business** · WhatsApp (387) 4484132 · vincularbusiness@gmail.com

## V28 · Caja, Equipo y RR HH, Club, configuración dinámica (12/11/2026)
Se llevó a esta demo lo nuevo del Sistema VB (visto en la demo de Di Parma), adaptado a un estudio contable:
- **Acceso oculto:** el sitio público ya no muestra el botón para volver al panel. Se entra con **doble clic (doble toque en el celular) sobre el logo** o el nombre del estudio, o 5 toques seguidos. También sirve la ruta `#acceso`. La demo arranca en el sitio público.
- **Caja y cobros** (`Administración`): turno con fondo inicial, cobro de honorarios (pagos mixtos, vuelto, recargo por crédito, un solo beneficio por cobro: gana el mayor entre nivel del Club y cupón), arqueo con Corte X / Corte Z y sellos SHA-256 encadenados con verificación. Atajos **F1** (cobrar) y **F12** (confirmar).
- **Equipo y RR HH:** legajos, fichaje por PIN, licencias y vacaciones con aprobación y saldo, documentos con vencimientos, nómina interna con CSV.
- **Club de clientes:** puntos por honorarios cobrados, niveles con descuento, cupones, premios canjeables, referidos y aniversarios con saludo por WhatsApp.
- **Configuración dinámica:** buscador (tecla `/`), secciones, tarjetas plegables con resumen, aviso «Sin guardar» y salto directo desde otras pantallas. Suma las tarjetas de Caja, RR HH, Club y Conexión con ARCA.
- **Menú lateral** con grupos plegables y **paleta Ctrl + K** (pantallas, clientes y acciones; tolera errores de tipeo).

Fuente: `fuente/` (`mod-a-caja.js`, `mod-b-equipo-club.js`, `mod-c-sistema.js`, `mod.css`). Para regenerar `index.html`: `cd fuente && python3 inyectar.py` (es idempotente). Los datos de ejemplo de estos módulos aparecen sólo con «Cargar datos de ejemplo».

## Escanear con el celular y sin control de edad
- **📷 Escanear** (botón flotante en el panel, en celular y tablet): lee códigos de barras (EAN, Code 128, etc.) y QR con la cámara y escribe el código en el campo que estabas usando (Vender, stock, ticket, patente, DNI, socio, cliente…) y lo confirma con Enter. Si no hay campo elegido usa el buscador de la pantalla. Linterna si el equipo la tiene y carga manual de respaldo. En Chrome/Android usa el lector del navegador; en iPhone carga un lector alternativo.
- **Sin verificación de edad ni horario de venta de alcohol** en la tienda online de las demos (queda solo en AlmacenRAVE). Se aplica en el armado (`vb_comercio.py`); para conservarla: `VB_EDAD=1`. La leyenda legal «Prohibida su venta a menores de 18 años» se mantiene donde hay bebidas alcohólicas (Ley 24.788).

## Botones flotantes ordenados
- Escanear 📷, Cobros 💸, «Cómo probar la demo» 💡 y el Asistente van en **una sola columna** abajo a la derecha, por encima de la barra inferior del celular y de la barra «Ver ticket y cobrar».
- En el celular son botones redondos de 44 px; se esconden mientras se desplaza la pantalla y mientras hay un diálogo abierto, y la página deja espacio abajo para que nada quede tapado. En compu el escáner aparece sólo en equipos táctiles.

## Vender más limpio
- **Renglón compacto:** nombre, cantidad con − y +, precio e importe en una línea; la categoría del renglón se oculta.
- **Fraccionar** aparece sólo en el renglón que estás editando, detrás del botón ✂️ (abierto si el renglón ya está fraccionado).
- **Compu:** el ticket es una columna fija; si hay muchos renglones se desplazan ellos y el **Total y «Cobrar» quedan siempre a la vista**.
- **Más acciones** (presupuesto, envío, ingreso y egreso de efectivo, pantalla del cliente, tickets en espera) plegadas debajo de «Cobrar».
- **Celular:** teclas F1–F12 y rubros en una fila deslizable, sin el texto de ayuda ni los avisos de impresora y lector, y barra «Ver ticket y cobrar» con el total.

## Mismo orden en todas las demos
- Al entrar al panel se abre **Resumen con «¿Qué querés hacer?»** (también en Centro de Salud y Gimnasio, que abrían en su tablero; el tablero sigue primero en su sección).
- El menú usa los mismos nombres: la web pública se llama **Tienda online**, **Carta online** (gastronomía), **Turnero online** (spa y salud) o **Web del gimnasio**; «Launch pad» pasa a **Primeros pasos**; la sección de clientes es **Clientes y fidelidad**; en Salud, **Gestión de caja** va primero en «Ventas y caja».

## Caja del día con movimiento y listas cómodas en el celular
- En la demo, la **caja abierta arranca a la mañana** y las ventas de ejemplo de hoy quedan dentro del turno, con un ingreso y un egreso de ejemplo: «Gestión de caja» muestra ventas, ticket promedio y efectivo esperado en lugar de ceros. Se hace una sola vez por juego de datos de ejemplo y nunca toca ventas reales.
- En el celular, las pestañas de categorías (Stock, Precios…) van en una fila deslizable en lugar de ocupar media pantalla.

## Abre con datos de ejemplo
- La primera visita abre con los **6 clientes de ejemplo completos** (monotributistas, responsable inscripto, sociedades y persona humana), con bandeja, vencimientos, deudas y honorarios cargados. «Empezar en limpio» sigue arriba para cargar la cartera real.

## Productos sin foto con ícono
- En Vender, los productos que no tienen foto muestran un **ícono del producto sobre un color suave** (🧉 yerba, 🍷 vino, ⌚ reloj, 🧢 gorra…) en lugar del carrito gris. Si no hay ícono para ese producto, va la inicial. Es sólo visual: no cambia los datos.

## Estética final de Vincular Business (06/12/2026)
- Azul institucional sobrio (claro y oscuro), sin dorado (sólo colores y letra: no cambia ninguna función ni dato). Plan VB Pro.
- Se aplica con `python3 <AlmacenRAVE>/tools/demos/vb_skin.py contable index.html` (idempotente).

## Mejoras de Vincular Business (24/12/2026)
- Menú lateral que se pliega solo o queda fijo, barra superior con íconos parejos y letra blanca en los botones azules (salía negra). No cambia funciones ni datos.
- Se aplica al final del armado con `python3 tools/vb_mejoras.py index.html` (repetible).

## Funciones de Vincular Business 1.0 (30/12/2026)
- **Calendario** en todas las pantallas (Alt + A): vencimientos impositivos, turnos, tareas, cobros de honorarios y recordatorios. **Calculadora** con IVA y contador de billetes (Alt + C).
- **Informes de honorarios** por concepto, cliente, responsable, día y estado, comparados con el período anterior, con planilla. Sólo administrador.
- **Asistente por voz**: se le pregunta hablando y contesta en voz alta. **Avisos y sonidos** de cada equipo y versión en Configuración.
- **Web** a todo el ancho con el botón «Entrar al sistema» (el ingreso quedaba vacío al llegar desde la web). Ícono propio para instalarlo.
- Corregido: letras negras sobre azul, Configuración desbordada en el celular y avisos de transferencias repetidos con los datos de ejemplo.
- Capa: `tools/vb_extras.js`, generada con `<AlmacenRAVE>/tools/ong/armar-extras.py contable tools/vb_extras.js`; se aplica última con `python3 tools/vb_extras.py index.html`. Prueba: `t/e2e_extras_1230.py`.
