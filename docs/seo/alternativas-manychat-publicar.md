# Publicar «Alternativas a ManyChat» (ES/EN)

Rama: `build/seo-bots-alternativas-manychat`. Páginas:
`/sigue-disponible/alternativas-manychat/` y `/en/still-available/manychat-alternatives/`.
**Publicadas el 4-dic-2026** (elección A de Ricardo): sin `noindex`, en `sitemap.xml` y `llms.txt`; ManyChat «Pro desde US$15»
(help.manychat.com Billing FAQ) y Tidio Starter US$29 solo personas / US$39 con Lyro (help.tidio.com, 24-nov); sin enlace a
`vs-sendpulse`. Pasos que se siguieron:

1. Antes: decidir el enlace a `/sigue-disponible/vs-sendpulse/`. Esa página vive en la rama
   `seo/contenido-p1` y todavía no está en main. Publicar p1 primero o quitar el enlace de la sección 4
   (ES) en `scripts/seo-alternativas-manychat.py`.
2. Revisar precios si pasaron más de 30 días desde el 1-dic-2026 (fuentes en el encabezado del script).
3. En `scripts/seo-alternativas-manychat.py`: `PREVIA = False`.
4. `python3 scripts/seo-alternativas-manychat.py && python3 scripts/seo-geo.py 2026-12-01 && python3 scripts/csp-meta.py && python3 scripts/seo.py`
   (`seo-geo.py` y `csp-meta.py` tocan otras páginas: dejar solo los cambios de estas dos y de `sitemap.xml`).
5. Opcional: agregar las 2 rutas a `llms.txt` y un enlace desde precios de `/sigue-disponible/` y `/en/still-available/`.
6. `bash scripts/correr-pruebas.sh` (con `CHROME` y `AXE`), sobre todo `seo-test.mjs`.
7. `git fetch origin main && git rebase origin/main`, fusionar a main (PR o fast-forward), push.
8. IndexNow: el flujo de CI lo manda solo con el push a main (`indexnow.mjs --desde HEAD~1 --hasta HEAD`).
   A mano: `node scripts/indexnow.mjs --urls https://neuri.tech/sigue-disponible/alternativas-manychat/,https://neuri.tech/en/still-available/manychat-alternatives/`
