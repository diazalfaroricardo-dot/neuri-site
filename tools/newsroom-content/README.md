# Contenido para redes desde el Newsroom de neuri.bots

Pedido de Ricardo (17-dic-2026): de cada artículo del Newsroom salen imágenes, reels y carruseles que llevan al artículo.

Por artículo: 1 carrusel de 5 láminas (1080x1350), 1 imagen (1080x1350) y 1 reel (1080x1920, 15 s, HyperFrames + GSAP).
Estilo aprobado por Ricardo el 5-dic: fondo del color de marca, Geist y un objeto de producto (celular, recibo, comentarios).

- `stills.py` escribe el HTML de cada lámina; `render-stills.cjs` lo pasa a PNG con Playwright.
- `reels.py` arma un proyecto HyperFrames por artículo; luego `npx hyperframes check` y `npx hyperframes render`.
- `preview.py` arma la galería de aprobación (reels, imágenes, carruseles, textos y links con UTM por red).

Links: Facebook, LinkedIn y Threads llevan el link del artículo con UTM (utm_campaign=newsroom). En Instagram va «link en el perfil»
más una historia con sticker de link. En TikTok y X no va ningún link.
Sonido: efectos de la librería de HyperFrames. Para música hace falta iniciar sesión en HyperFrames/HeyGen o tener una pista con licencia.
Sin riesgo legal (Ricardo, 17-dic): las piezas de redes no nombran a ninguna otra marca ni muestran precios de terceros; las comparaciones con nombre viven solo en los artículos, con fuente y fecha. Ejemplos con «números inventados» o «ejemplo de conversación»; sin testimonios ni promesas de resultados; hashtags sin marcas.
Desde el 18-dic-2026 (pedido de Ricardo) las piezas del Newsroom salen sin aprobación, 3 por artículo (carrusel, imagen y reel), si pasan la revisión de config/newsroom-diario, punto 9b.
