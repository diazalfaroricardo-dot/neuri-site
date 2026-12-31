# Publicar el Newsroom de neuri.bots (ES/EN)

Rama: `build/newsroom-bots-1217`. Generador: `scripts/newsroom-bots.py` (pedido de Ricardo, 17-dic-2026).

Páginas: `/sigue-disponible/newsroom/` y `/en/still-available/newsroom/` (índice + 3 artículos cada uno + `feed.xml`).
Entradas: «Newsroom» en el nav y pie de la landing de neuri.bots (ES/EN), en el encabezado y pie de las páginas
secundarias de bots (`scripts/brand-chrome.py`) y en el pie de neuri.tech (`/` y `/es/`).

Estado: PUBLICADO el 17-dic-2026 con el «dale» de Ricardo. Desde ese día la tarea programada «Newsroom neuri.bots — artículo diario» agrega un artículo al día (reglas en Mission Control, config/newsroom-diario).

Al tener su sí:
1. Revisar precios de ManyChat si pasaron más de 30 días desde el 17-dic-2026 (fuentes en el encabezado del script).
2. `PREVIA = False` en `scripts/newsroom-bots.py`.
3. `python3 scripts/newsroom-bots.py && python3 scripts/brand-chrome.py && python3 scripts/csp-meta.py && python3 scripts/seo.py`
   (dejar solo los cambios de bots/newsroom y `sitemap.xml`).
4. `llms.txt`, sección neuri.bots: `- Newsroom: [English](https://neuri.tech/en/still-available/newsroom/) · [Español](https://neuri.tech/sigue-disponible/newsroom/)`.
   Después de actualizar `sitemap.xml`, correr `python3 scripts/llms-newsroom.py`: pone cada artículo con su título y descripción en `llms.txt`.
5. `bash scripts/correr-pruebas.sh`, PR a main, push. IndexNow sale solo con el push a main.
6. Cada artículo nuevo: agregarlo a `ART` en el script (ES y EN, fuentes con fecha) y volver a correrlo.
