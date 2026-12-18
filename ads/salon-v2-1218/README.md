# Salón v2 (18-dic-2026): vista previa, sin publicar

Video de 15 s, 1080×1920, 30 cps, para Click-to-WhatsApp de neuri.bots. Mesa de salón en 3D (Three.js); los chats son de ejemplo.

- `neuri-bots-salon-v2-9x16.mp4`: video final
- `portada-salon-v2.jpg`: portada (segundo 1.9)
- `fuente/`: escena, captura y sonido

Para rehacerlo, dentro de una copia de `fuente/`:
1. `npm pack three@0.160.0 && tar xzf three-0.160.0.tgz` (MIT).
2. Copia `geist-latin-wght.woff2` e `instrument-serif-latin-400-italic.woff2` de `assets/fonts/`.
3. Copia `demo.mp3` (CC0) de `kit-musica-1210` en el repo neuri-bazar.
4. `python3 -m http.server 8931` en esa carpeta.
5. `node shot.mjs v 0 225 p1.mp4` y `node shot.mjs v 225 450 p2.mp4`.
6. `python3 mix.py` junta las dos partes y pone el sonido.
