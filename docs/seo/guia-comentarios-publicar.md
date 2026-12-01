# Publicar «Cómo contestar comentarios y DMs automáticamente» (ES/EN)

Rama: `build/seo-bots-guia-comentarios`. Páginas:
`/sigue-disponible/contestar-comentarios-instagram/` y `/en/still-available/auto-reply-instagram-comments/`.
Hoy llevan `noindex` y no están en `sitemap.xml` (vista previa). Solo con el sí de Ricardo:

1. Antes: tomar las 5 capturas pendientes (pasos 4 a 8) del negocio de prueba en Mi asistente, ES y EN,
   a 390 px: conectar Instagram, conectar WhatsApp, conectar TikTok, asistente de comentarios + palabra,
   bandeja. Guardarlas en `img/guia-comentarios-<paso>-<es|en>.jpg` y cambiar `pendiente(...)` por
   `figura(...)` en `scripts/seo-guia-comentarios.py` (con su `image` en el HowTo).
2. Confirmar en `https://sd.neuri.tech/estado` que siguen igual: `tiktok` on, `tiktokDm` (si ya está
   «on», cambiar «pronto» por «sí» en la tabla, el paso 6 y la pregunta de TikTok), `whatsapp` on,
   `cerebroComentarios` y `palabraMagica` on.
3. Revisar las fuentes si pasaron más de 30 días desde el 1-dic-2026 (lista en el encabezado del script),
   sobre todo el cobro de WhatsApp y las reglas de Private Replies.
4. En `scripts/seo-guia-comentarios.py`: `PREVIA = False`.
5. `python3 scripts/seo-guia-comentarios.py && python3 scripts/seo-geo.py AAAA-MM-DD && python3 scripts/csp-meta.py && python3 scripts/seo.py`
   (`seo-geo.py` y `csp-meta.py` tocan otras páginas: dejar solo los cambios de estas dos y de `sitemap.xml`).
6. Opcional: agregar las 2 rutas a `llms.txt` y un enlace desde «Cómo funciona» de `/sigue-disponible/` y
   `/en/still-available/`.
7. `bash scripts/correr-pruebas.sh` (con `CHROME` y `AXE`), sobre todo `seo-test.mjs` y `l10-imagenes-test.mjs`.
8. `git fetch origin main && git rebase origin/main`, fusionar a main (PR o fast-forward), push.
9. IndexNow: el flujo de CI lo manda solo con el push a main. A mano:
   `node scripts/indexnow.mjs --urls https://neuri.tech/sigue-disponible/contestar-comentarios-instagram/,https://neuri.tech/en/still-available/auto-reply-instagram-comments/`

Nota: Google ya no muestra resultados enriquecidos de HowTo (desde 2023); el marcado HowTo queda para
otros buscadores y asistentes de IA. El FAQPage coincide con las preguntas visibles.
