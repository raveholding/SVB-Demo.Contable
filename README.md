# Estudio Contable · demo de Vincular Business

https://raveholding.github.io/SVB-Demo.Contable/

Desde el 2/1/2027 se arma con la **fuente única** (AlmacenRAVE, capa `fuente/modulos/capas/contable`). No editar `index.html` a mano.

- Armar: `sh tools/demos/build-demos.sh <salida> contable`
- Probar: `python3 fuente/pruebas/ctb1.py <salida>/contable/index.html`

Arranca con lo básico de un estudio. Lo demás se prende en Sistema → Módulos. Los datos son de ejemplo y la sincronización con ARCA es simulada.
La carpeta `servidor/` es la API opcional de la demo anterior. La versión anterior queda en el historial (commit f3a568e).
