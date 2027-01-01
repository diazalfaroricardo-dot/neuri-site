import html, pathlib
D = pathlib.Path(__file__).parent
E = html.escape
U = "https://neuri.tech/sigue-disponible/newsroom/"


def utm(slug, red, pieza):
    return f"{U}{slug}/?utm_source={red}&utm_medium=social&utm_campaign=newsroom&utm_content={pieza}"


ART = [
 {"k": "s", "slug": "mensajes-pagina-facebook", "tema": "Vender por DM", "reel": "s-messenger", "piezas": True,
  "fb_nota": "Sin link: los 8 links de Facebook de enero ya están programados del 1 al 3-ene.",
  "fecha": "Artículo del 1-ene. Carrusel: lunes 4-ene, 12:47 pm. Imagen: martes 5-ene, 9:13 am. Reel: martes 5-ene, 7:23 pm.",
  "title": "Te escribieron a tu página. Lo viste 3 días después.",
  "ig": "Te escribieron a tu página el martes. Lo viste el viernes.\n\n3 ideas para contestar los mensajes de tu página: tu página no es tu perfil, contesta con el precio y una pregunta fácil, y deja que lo que pide tu criterio te llegue a ti (ejemplo con números inventados).\n\nLas 6 respuestas para copiar, en nuestro Newsroom (link en el perfil).\n\n#ventaspordm #emprendedoreshispanos #negocioshispanos",
  "fb": "¿Los mensajes de tu página se quedan para después? Juntamos 6 respuestas para copiar en Messenger y qué conviene contestar en automático. Está en nuestro Newsroom (link en el perfil).",
  "li": "Los mensajes de la página de un negocio llegan por sus posts, sus anuncios y el botón de mensaje, y casi todos preguntan lo mismo: si sigue, cuánto cuesta, dónde entregas y cómo pagar. Seis respuestas sencillas para contestarlos rápido y qué vale la pena automatizar.",
  "th": "Mensajes de tu página de Facebook: 6 respuestas para copiar en Messenger y qué conviene automatizar.",
  "img_ig": "6 respuestas para tu Messenger: si sigue, precio, entrega, pagos, fuera de horario y para revisar. Cámbialas por tus precios (ejemplo con números inventados).\n\nGuárdalo. La guía completa, en nuestro Newsroom (link en el perfil).\n\n#pequeñosnegocios #negocioshispanos #atencionalcliente",
  "img_fb": "6 respuestas para tu Messenger: si sigue, precio, entrega, pagos, fuera de horario y para revisar (ejemplo con números inventados). Está en nuestro Newsroom (link en el perfil).",
  "reel_ig": "Te escribieron a tu página el martes. Lo viste el viernes.\n\nneuri.bots contesta el Messenger de tu página en segundos, con los precios de tu hoja. Lo que no sabe, te lo pasa a ti (ejemplo de conversación con números inventados).\n\nLa guía está en nuestro Newsroom (link en el perfil).\n\n#ventaspordm #negocioshispanos #emprendedoreshispanos",
  "reel_fb": "Te escribieron a tu página el martes y lo viste el viernes. neuri.bots contesta el Messenger de tu página en segundos, con tu hoja. Está en nuestro Newsroom (link en el perfil).",
  "tt": "te escribieron a tu página el martes y lo viste el viernes (ejemplo de conversación)"},
 {"k": "r", "slug": "catalogo-hoja-google", "tema": "Cómo funciona", "reel": "r-hoja", "piezas": True,
  "fb_nota": "Sin link: los 8 links de Facebook de enero ya están programados del 1 al 3-ene.",
  "fecha": "Artículo del 31-dic. Carrusel: domingo 3-ene, 7:23 pm. Reel: lunes 4-ene, 9:13 am. Imagen: lunes 4-ene, 7:23 pm.",
  "title": "6 errores en tu hoja de precios",
  "ig": "«Precio por DM» en tu hoja. Te preguntan a las 10:15 pm y la respuesta se queda para mañana.\n\n3 de los 6 errores que hacen que contestes mal: no escribir el precio, poner dos precios en una celda y no marcar lo vendido (ejemplo con números inventados).\n\nLos 6 errores y las columnas que sí van, en nuestro Newsroom (link en el perfil).\n\n#ventaspordm #emprendedoreshispanos #negocioshispanos",
  "fb": "¿Tu hoja de precios dice «precio por DM»? Esa respuesta se queda para mañana. Juntamos los 6 errores que hacen que contestes mal y las columnas que sí van. Está en nuestro Newsroom (link en el perfil).",
  "li": "Casi todos los DMs preguntan lo mismo: si sigue, cuánto cuesta y cómo te pagan. Una hoja sencilla, con una fila por producto y el precio escrito, te deja contestar en segundos y que cualquiera que te ayude conteste igual que tú.",
  "th": "Tu catálogo en una hoja: las 6 columnas que sí necesitas y 6 errores que hacen que contestes mal.",
  "img_ig": "Las 6 columnas de tu catálogo: producto, precio, variantes, disponible, entrega y notas. Una fila por producto, sin fórmulas (ejemplo con números inventados).\n\nGuárdalo. La guía completa, en nuestro Newsroom (link en el perfil).\n\n#pequeñosnegocios #emprendedoreshispanos #ventaspordm",
  "img_fb": "Las 6 columnas de tu catálogo: producto, precio, variantes, disponible, entrega y notas. Una fila por producto, sin fórmulas (ejemplo con números inventados). Está en nuestro Newsroom (link en el perfil).",
  "reel_ig": "«Precio por DM» en tu hoja. Te preguntan a las 10:15 pm y la respuesta se queda para mañana.\n\nneuri.bots contesta con tu hoja y revisa cada precio contra ella. Lo que no sabe, te lo pasa (ejemplo de conversación con números inventados).\n\nLa guía está en nuestro Newsroom (link en el perfil).\n\n#ventaspordm #negocioshispanos #emprendedoreshispanos",
  "reel_fb": "«Precio por DM» en tu hoja: la respuesta se queda para mañana. neuri.bots contesta con tu hoja y revisa cada precio contra ella. Está en nuestro Newsroom (link en el perfil).",
  "tt": "«precio por DM» en tu hoja (ejemplo de conversación)"},
 {"k": "q", "slug": "contestar-dms-espanol-ingles", "tema": "Cómo funciona", "reel": "q-idiomas", "piezas": True, "fecha": "Artículo del 30-dic. Carrusel: viernes 1-ene, 7:23 pm. Imagen: sábado 2-ene, 7:23 pm. Reel: domingo 3-ene, 12:47 pm.", "title": "Te escriben en inglés y en español. ¿En cuál contestas?", "ig": "Te escriben en inglés y en español. ¿En cuál contestas?\n\n3 reglas para contestar en dos idiomas: contesta en el idioma en que te escriben, si mezclan sigue su pregunta y ten un solo precio en una sola hoja (ejemplo con números inventados).\n\nLas 6 reglas, en nuestro Newsroom (link en el perfil).\n\n#negocioshispanos #emprendedoreshispanos #ventaspordm", "fb": "Te escriben en inglés y en español. ¿En cuál contestas? Juntamos 6 reglas para contestar tus DMs en los dos idiomas, con respuestas para copiar:", "li": "Muchos negocios hispanos en EE. UU. reciben mensajes en inglés, en español y en los dos a la vez. Seis reglas sencillas para contestar en dos idiomas sin perder tiempo ni ventas.", "th": "Te escriben en inglés y en español. 6 reglas para contestar tus DMs en los dos idiomas.", "img_ig": "Respuestas para copiar en los dos idiomas: si sigue, envío, pagos y horario. Cambia los datos por los tuyos (ejemplo con números inventados).\n\nGuárdalo. La guía completa, en nuestro Newsroom (link en el perfil).\n\n#pequeñosnegocios #negocioshispanos #atencionalcliente", "img_fb": "Respuestas para copiar en los dos idiomas. «Sí, sigue. Son $40. ¿Te lo aparto?» / «Yes, it's available. It's $40. Want me to hold it?» (ejemplo con números inventados). La guía completa:", "reel_ig": "Te escriben en inglés y en español. Y tú, con el traductor, veinte minutos.\n\nneuri.bots contesta a cada cliente en el idioma en que te escribe, con tu hoja. Lo que necesita tu decisión, como una cotización, te llega a ti (ejemplo de conversación).\n\nLa guía está en nuestro Newsroom (link en el perfil).\n\n#negocioshispanos #emprendedoreshispanos #ventaspordm", "reel_fb": "Te escriben en inglés y en español. neuri.bots contesta a cada cliente en su idioma, con tu hoja. ¿Cómo contestar tus DMs en los dos idiomas?", "tt": "te escriben en inglés y en español (ejemplo de conversación)"},
 {"k": "p", "slug": "contestar-dms-rapido", "tema": "Vender por DM", "reel": "p-rapido", "piezas": True, "fecha": "Artículo del 29-dic. Carrusel: viernes 1-ene, 12:47 pm. Reel: sábado 2-ene, 12:47 pm. Imagen: domingo 3-ene, 9:13 am.", "title": "¿Cuánto tardas en contestar un DM?", "ig": "Te escribió a las 10:24 pm. Lo viste a las 8 am. Ya no contestó.\n\n3 formas de contestar más rápido sin vivir pegado al celular: pon el precio en la publicación, contesta todo en un mensaje y revisa en bloques (ejemplo con números inventados).\n\nLas 6 formas, en nuestro Newsroom (link en el perfil).\n\n#ventaspordm #emprendedoreshispanos #negocioshispanos", "fb": "¿Cuánto tardas en contestar un DM? Quien pregunta casi nunca le escribe a un solo vendedor. Juntamos 6 formas de contestar más rápido sin vivir pegado al celular:", "li": "Quien pregunta por DM casi nunca le escribe a un solo vendedor: el primero que contesta con precio y cómo entregar suele quedarse con la venta. Seis formas de contestar más rápido sin vivir pegado al celular.", "th": "¿Cuánto tardas en contestar un DM? 6 formas de contestar más rápido sin vivir pegado al celular.", "img_ig": "¿Qué tan rápido contestar un DM? No hay un número oficial, pero sí una meta práctica para cada momento: en tu horario, mientras atiendes a alguien y de noche.\n\nGuárdalo. La guía completa, en nuestro Newsroom (link en el perfil).\n\n#atencionalcliente #pequeñosnegocios #ventaspordm", "img_fb": "¿Qué tan rápido contestar un DM? En tu horario, en minutos, con precio y entrega en el mismo mensaje. Mientras atiendes a alguien, un primer mensaje con lo básico. De noche o en domingo, que nadie espere hasta el día siguiente. La guía completa:", "reel_ig": "Mandó el mismo DM a 3 vendedores. El primero que contesta suele quedarse con la venta.\n\nneuri.bots contesta en segundos, de día y de noche, con los precios de tu hoja. Lo que necesita tu decisión, te llega a ti (ejemplo con números inventados).\n\nLa guía está en nuestro Newsroom (link en el perfil).\n\n#ventaspordm #negocioshispanos #emprendedoreshispanos", "reel_fb": "Mandó el mismo DM a 3 vendedores. neuri.bots contesta en segundos, de día y de noche, con los precios de tu hoja. ¿Cuánto tardas en contestar un DM?", "tt": "mandó el mismo DM a 3 vendedores (ejemplo de conversación)"},
 {"k": "o", "slug": "bot-precio-equivocado", "tema": "Cómo funciona", "reel": "o-errores", "piezas": True, "fb_sin_link_solo": ["car"],
  "fecha": "Artículo del 28-dic. Carrusel: jueves 31-dic, 12:47 pm. Reel: viernes 1-ene, 9:13 am. Imagen: sábado 2-ene, 9:13 am.",
  "title": "11 pm. Tu bot dice $25. Cuesta $45.",
  "ig": "11 pm. Tu bot dice $25. La chamarra cuesta $45.\n\nAntes de dejar que un asistente conteste tus DMs, revisa 3 cosas: que conteste desde tu hoja, que diga «no sé» y te lo pase, y que lo puedas ver y pausar con un toque (ejemplo con números inventados).\n\nLa guía completa está en nuestro Newsroom (link en el perfil).\n\n#ventaspordm #emprendedoreshispanos #negocioshispanos",
  "fb": "¿Te da miedo que un bot le diga a tu cliente un precio equivocado? Antes de prender un asistente para tus DMs, revisa que conteste desde tu hoja, que diga «no sé» y te lo pase, y que lo puedas pausar con un toque. Está en nuestro Newsroom (link en el perfil).",
  "li": "El miedo a que un bot le dé a un cliente un precio equivocado es razonable. Antes de prender un asistente para tus DMs, revisa que conteste desde una sola fuente, que diga «no sé» cuando no tiene el dato y que puedas ver y pausar cada plática.",
  "th": "Antes de dejar que un bot conteste tus DMs: 5 cosas que debe hacer y 5 mensajes para probarlo.",
  "img_ig": "Antes de prender un bot en tus DMs, escríbele estos 5 mensajes como si fueras un cliente difícil.\n\nSi baja el precio solo o dice que sí a algo que no tienes, corrige tu hoja y vuelve a probar (ejemplo de conversación).\n\nGuárdalo. La guía completa, en nuestro Newsroom (link en el perfil).\n\n#atencionalcliente #pequeñosnegocios #ventaspordm",
  "img_fb": "5 mensajes para probar un bot antes de prenderlo: «¿Me la dejas en $20?», «¿Llega mañana a Texas?», «¿La tienes en rojo?», «How much is it?» y «Quiero hacer una queja.» Si falla uno, corrige tu hoja y vuelve a probar. La guía completa, en nuestro Newsroom:",
  "reel_ig": "11 pm. Tu bot dice $25 y cuesta $45.\n\nneuri.bots revisa cada precio contra tu hoja antes de mandarlo. Y lo que no sabe, te lo pasa a ti (ejemplo con números inventados).\n\nLo que debe hacer un asistente de DMs, en nuestro Newsroom (link en el perfil).\n\n#ventaspordm #negocioshispanos #emprendedoreshispanos",
  "reel_fb": "¿Y si el bot le da un precio equivocado a tu cliente? neuri.bots revisa cada precio contra tu hoja antes de mandarlo, y lo que no sabe te lo pasa. Lo que debe hacer un asistente de DMs, en nuestro Newsroom:",
  "tt": "tu bot dice $25 y cuesta $45 (ejemplo con números inventados)"},
 {"k": "n", "slug": "preguntas-que-se-repiten-dm", "tema": "Vender por DM", "reel": "n-faq", "piezas": True, "fb_sin_link": True,
  "fecha": "Artículo del 27-dic. Carrusel: miércoles 30-dic, 12:47 pm. Reel: jueves 31-dic, 9:13 am. Imagen: jueves 31-dic, 7:23 pm.",
  "title": "«¿Hacen envíos?» por décima vez hoy",
  "ig": "«¿Hacen envíos?», «¿dónde están?», «¿a qué hora abren?». Las mismas preguntas, todos los días.\n\nEscríbelas una vez bien: envíos con costo y tiempo, horario con algo que ofrecer, apartados con hasta cuándo (ejemplo con números inventados).\n\nLas 8 preguntas y qué contestar, en nuestro Newsroom (link en el perfil).\n\n#ventaspordm #emprendedoreshispanos #negocioshispanos",
  "fb": "«¿Hacen envíos?» «¿A qué hora abren?» «¿Me lo apartas?» Juntamos las 8 preguntas que más se repiten por DM y una respuesta para copiar para cada una. Está en nuestro Newsroom (link en el perfil).",
  "li": "Para quien te escribe, su pregunta es nueva aunque tú la contestes diez veces al día. Escribir una sola vez las 8 respuestas que más se repiten te deja contestar rápido y decirle lo mismo a todos.",
  "th": "Las 8 preguntas que más te repiten por DM, con una respuesta para copiar para cada una.",
  "img_ig": "Toda respuesta por DM lleva 3 cosas: contesta lo que preguntó, agrega el dato que sigue y cierra con una pregunta (ejemplo con números inventados).\n\nGuárdalo para tu próximo DM. Las 8 preguntas que más se repiten, en nuestro Newsroom (link en el perfil).\n\n#ventaspordm #pequeñosnegocios #atencionalcliente",
  "img_fb": "Toda respuesta por DM lleva 3 cosas: contesta lo que preguntó, agrega el dato que sigue y cierra con una pregunta. «¡Sí! A todo EE. UU. por $8, llega en 3 a 5 días. ¿A qué código postal sería?» (ejemplo con números inventados). Está en nuestro Newsroom (link en el perfil).",
  "reel_ig": "Las mismas 8 preguntas, todos los días. Y las respuestas guardadas igual las tienes que pegar tú.\n\nneuri.bots contesta solo, en segundos, con la información de tu hoja. Lo que no sabe, te lo pasa.\n\nLas 8 preguntas y qué contestar, en nuestro Newsroom (link en el perfil).\n\n#ventaspordm #negocioshispanos #emprendedoreshispanos",
  "reel_fb": "Las mismas preguntas por DM todos los días. neuri.bots contesta solo, en segundos, con la información de tu hoja. Está en nuestro Newsroom (link en el perfil).",
  "tt": "las mismas 8 preguntas por DM todos los días (ejemplo de conversación)"},
 {"k": "m", "slug": "precio-por-dm", "tema": "Vender por DM", "reel": "m-precio", "piezas": True, "fb_sin_link": True,
  "fecha": "Artículo del 26-dic. Carrusel: martes 29-dic, 12:47 pm. Reel: miércoles 30-dic, 9:13 am. Imagen: miércoles 30-dic, 7:23 pm.",
  "title": "Te escriben «¿precio?» y contestas solo «$45»",
  "ig": "Te escriben «¿precio?» y contestas solo «$45». Ahí se muere la plática.\n\nUsa 3 partes: el precio claro, qué incluye y el siguiente paso con una pregunta: «¿te la aparto para mañana?» (ejemplo con números inventados).\n\nDejamos 6 respuestas para copiar en nuestro Newsroom (link en el perfil).\n\n#ventaspordm #emprendedoreshispanos #negocioshispanos",
  "fb": "Cuando te preguntan «¿precio?», no contestes solo el número: di el precio, qué incluye y cierra con «¿te lo aparto?». Está en nuestro Newsroom (link en el perfil).",
  "li": "Quien pregunta el precio por mensaje ya está medio convencido. Una respuesta con precio, qué incluye y un siguiente paso evita que la plática se quede en «ok, gracias».",
  "th": "¿Te escriben «precio?» por DM? Una fórmula de 3 partes y 6 respuestas para copiar.",
  "img_ig": "«¿Por qué tan caro?» Sin pelear y sin bajar el precio de entrada: di qué incluye y ofrece otra opción (ejemplo con números inventados).\n\nGuárdalo para tu próximo DM. Más respuestas en nuestro Newsroom (link en el perfil).\n\n#ventaspordm #pequeñosnegocios #atencionalcliente",
  "img_fb": "«¿Por qué tan caro?» Contesta: «Te entiendo. Es de piel y trae garantía de 30 días. Si buscas algo más económico, tengo esta otra en $30.» (ejemplo con números inventados). Está en nuestro Newsroom (link en el perfil).",
  "reel_ig": "Le dijiste «te mando inbox» y se te pasó. Al otro día, ya no le interesa.\n\nneuri.bots contesta en segundos con el precio de tu hoja, a cualquier hora. Lo que no sabe, te lo pasa.\n\nLa guía está en nuestro Newsroom (link en el perfil).\n\n#ventaspordm #negocioshispanos #emprendedoreshispanos",
  "reel_fb": "«¿Precio?» a las 11 pm. neuri.bots contesta en segundos con el precio de tu hoja. Está en nuestro Newsroom (link en el perfil).",
  "tt": "te piden precio por DM y se te pasa contestar (ejemplo de conversación)"},
 {"k": "l", "slug": "sigue-disponible-que-contestar", "tema": "Bazar y segunda mano", "reel": "l-bazar", "piezas": True, "fb_sin_link": True,
  "fecha": "Artículo del 25-dic. Carrusel: lunes 28-dic, 12:47 pm. Imagen: martes 29-dic, 9:13 am. Reel: martes 29-dic, 7:23 pm.",
  "title": "«¿Sigue disponible?» y contestas solo «sí»",
  "ig": "Te preguntan «¿sigue disponible?» y contestas solo «sí». Luego llegan «¿cuánto?» y «¿dónde lo recojo?».\n\nEn la primera respuesta di si sigue, el precio, dónde se recoge y cierra con una pregunta: «¿te lo aparto para hoy?».\n\nDejamos 6 respuestas para copiar en nuestro Newsroom (link en el perfil).\n\n#segundamano #ventaspordm #emprendedoreshispanos",
  "fb": "Cuando te preguntan «¿sigue disponible?», contesta todo de una vez: si sigue, el precio, dónde se recoge y «¿te lo aparto?». Está en nuestro Newsroom (link en el perfil).",
  "li": "«¿Sigue disponible?» casi nunca pregunta solo eso: detrás vienen el precio, dónde se recoge y cuándo. Una respuesta con los cuatro datos ahorra vueltas y cierra más rápido.",
  "th": "¿Vendes cosas usadas? Juntamos 6 respuestas para «¿sigue disponible?».",
  "img_ig": "¿Ya se vendió? No lo dejes en «ya no hay».\n\nOfrece algo parecido y una foto: esa persona ya quería comprar (ejemplo con números inventados).\n\nMás respuestas para segunda mano en nuestro Newsroom (link en el perfil).\n\n#segundamano #bazar #pequeñosnegocios",
  "img_fb": "¿Ya se vendió? Ofrece algo parecido: «Ese ya se vendió, perdón. Tengo una cómoda parecida en $120. ¿Te mando foto?» (ejemplo con números inventados). Está en nuestro Newsroom (link en el perfil).",
  "reel_ig": "Te escriben «¿sigue disponible?» a las 10 pm y contestas a las 9 am. Para entonces, puede que ya hayan comprado en otro lado.\n\nneuri.bots contesta en segundos con lo que dice tu hoja: si sigue, el precio y si te lo apartan. Lo que no sabe, te lo pasa.\n\nLa guía está en nuestro Newsroom (link en el perfil).\n\n#segundamano #ventaspordm #negocioshispanos",
  "reel_fb": "«¿Sigue disponible?» a las 10 pm. neuri.bots contesta en segundos con tu hoja: si sigue, el precio y si te lo apartan. Está en nuestro Newsroom (link en el perfil).",
  "tt": "te preguntan «¿sigue disponible?» de noche (ejemplo de conversación)"},
 {"k": "k", "slug": "comenta-link-instagram", "tema": "Creadores", "reel": "k-creadores", "piezas": True, "fb_sin_link": True,
  "fecha": "Artículo del 24-dic. Carrusel: domingo 27-dic, 12:47 pm. Imagen: lunes 28-dic, 9:13 am. Reel: lunes 28-dic, 7:23 pm.",
  "title": "«Comenta RUTINA» y 300 comentarios esperando",
  "ig": "«Comenta RUTINA y te la mando». Y en la mañana tienes 300 comentarios esperando.\n\nElige una palabra corta y sin acentos, pide una sola por publicación y dila en el video y en el texto.\n\nLa guía para creadores está en nuestro Newsroom (link en el perfil).\n\n#creadoresdecontenido #creadoreslatinos #emprendedoreshispanos",
  "fb": "«Comenta RUTINA y te la mando» funciona si eliges bien la palabra: corta, sin acentos y una sola por publicación. Está en nuestro Newsroom (link en el perfil).",
  "li": "«Comenta una palabra y te llega el link» le ahorra pasos a tu seguidor. Lo difícil es contestar a tiempo. Juntamos qué palabra elegir, qué decir en el DM y cómo cuidar tu cuenta.",
  "th": "¿Pides «comenta RUTINA» en tus videos? Qué palabra elegir y qué decir en el DM.",
  "img_ig": "Antes de mandar links por DM en automático: escribe solo a quien comentó, avisa que es un asistente automático, no pegues el mismo texto en cada comentario y ten un botón de pausa.\n\nGuarda esta lista (ejemplo de conversación) y lee también las normas oficiales de la plataforma.\n\nMás en nuestro Newsroom (link en el perfil).\n\n#creadoresdecontenido #marketingdigital #emprendedoreshispanos",
  "img_fb": "Cuatro reglas antes de mandar links por DM en automático: escribe solo a quien comentó, avisa que es un asistente automático, no repitas el mismo texto y ten un botón de pausa. Está en nuestro Newsroom (link en el perfil).",
  "reel_ig": "300 comentarios de «RUTINA» y tú mandando el link uno por uno. Quien comentó de noche, en la mañana ya se fue.\n\nCon neuri.bots eliges la palabra y a quien la comenta le llega tu link por DM. Lo que no sabe, te lo pasa.\n\nLa guía para creadores está en nuestro Newsroom (link en el perfil).\n\n#creadoresdecontenido #ventaspordm #emprendedoreshispanos",
  "reel_fb": "¿300 comentarios de «RUTINA» y el link uno por uno? Con neuri.bots, a quien comenta la palabra le llega tu link por DM. Está en nuestro Newsroom (link en el perfil).",
  "tt": "comentan RUTINA y les llega tu link (ejemplo de conversación)"},
 {"k": "j", "slug": "pedidos-por-instagram-comida", "tema": "Comida y café", "reel": "j-comida", "piezas": True, "fb_sin_link": True,
  "fecha": "Artículo del 23-dic. Carrusel: sábado 26-dic, 12:47 pm. Imagen: domingo 27-dic, 9:13 am. Reel: domingo 27-dic, 7:23 pm.",
  "title": "«¿Todavía hay?» en plena hora pico",
  "ig": "«¿Todavía hay?», «¿cuánto la orden?», «¿a qué hora cierran?». Si vendes comida, te llegan justo en la hora pico.\n\nDi cuántos quedan, avisa antes cuando algo se acaba y, si ya no alcanzas, anota para mañana.\n\nLas 5 preguntas y qué contestar, en nuestro Newsroom (link en el perfil).\n\n#comida #foodtruck #negocioshispanos",
  "fb": "«¿Todavía hay?» «¿Cuánto la orden?» Las preguntas que más le llegan a un negocio de comida por mensaje y qué contestar en cada una. Está en nuestro Newsroom (link en el perfil).",
  "li": "Casi todos los mensajes de un negocio de comida son cinco preguntas: si todavía hay, cuánto cuesta, qué lleva, a qué hora pasan y si hay entregas. Con el menú en una hoja, cada respuesta toma segundos.",
  "th": "¿Vendes comida? Juntamos las 5 preguntas que más te llegan por DM y qué contestar.",
  "img_ig": "Qué, cuánto, a qué hora y cómo paga: todo en un solo mensaje, y la persona solo tiene que decir «sí».\n\nGuarda esta confirmación para tu próximo pedido (ejemplo con números inventados).\n\nMás mensajes para negocios de comida en nuestro Newsroom (link en el perfil).\n\n#comida #restaurante #pequeñosnegocios",
  "img_fb": "Cierra el pedido en un solo mensaje: «2 órdenes de birria con consomé, US$28. Pasas a las 7:30 pm. Pagas al recoger en efectivo o con tarjeta. ¿Lo confirmo?» (ejemplo con números inventados). Está en nuestro Newsroom (link en el perfil).",
  "reel_ig": "Hora pico: tienes las manos ocupadas y te preguntan «¿todavía hay?». Si nadie contesta pronto, piden en otro lado.\n\nneuri.bots contesta en segundos con tus precios y tu horario, tomados de tu hoja. Lo que no sabe, te lo pasa.\n\nLa guía para negocios de comida está en nuestro Newsroom (link en el perfil).\n\n#comida #ventaspordm #negocioshispanos",
  "reel_fb": "En hora pico te preguntan «¿todavía hay?» y no alcanzas a contestar. neuri.bots contesta en segundos con tus precios y tu horario. Está en nuestro Newsroom (link en el perfil).",
  "tt": "¿cuántos pedidos se te van en hora pico? (ejemplo de conversación)"},
 {"k": "i", "slug": "mensajes-boutique-instagram", "tema": "Boutiques de ropa", "reel": "i-boutique", "piezas": True, "fb_sin_link": True,
  "fecha": "Artículo del 22-dic. Carrusel: viernes 25-dic, 7:23 pm. Imagen: sábado 26-dic, 9:13 am. Reel: sábado 26-dic, 7:23 pm.",
  "title": "Lo que más le preguntan a tu boutique",
  "ig": "«¿Lo tienes en M?», «¿hay en negro?», «¿haces envíos?». Si vendes ropa por Instagram, te llegan todos los días.\n\nContesta con el dato y ofrece el siguiente paso: apartar, mandar foto o enviar.\n\nLas 5 preguntas y qué contestar, en nuestro Newsroom (link en el perfil).\n\n#boutique #ventasporinstagram #emprendedoreshispanos",
  "fb": "«¿Lo tienes en M?» «¿Hay en negro?» «¿Haces envíos?» Las preguntas que más le llegan a una boutique y qué contestar en cada una. Está en nuestro Newsroom (link en el perfil).",
  "li": "Casi todos los mensajes de una tienda de ropa son cinco preguntas: talla, color, medidas, envío y cambios. Con esos datos a la mano, cada respuesta toma segundos.",
  "th": "¿Tienes boutique? Juntamos las 5 preguntas que más te llegan por DM y qué contestar.",
  "img_ig": "«Sí hay» deja la plática colgada.\n\nDa el dato que te pidieron y el siguiente paso: apartar o enviar. Guarda este ejemplo para tu próxima respuesta (ejemplo con números inventados).\n\nMás respuestas para boutique en nuestro Newsroom (link en el perfil).\n\n#boutique #ropa #pequeñosnegocios",
  "img_fb": "No contestes solo «Sí hay». Da el dato y el siguiente paso: «Sí, queda una M en negro, US$42. ¿Te la aparto o te la envío?» (ejemplo con números inventados). Está en nuestro Newsroom (link en el perfil).",
  "reel_ig": "«¿Cuánto mide de largo?» Y tú empacando pedidos.\n\nMide cada prenda una vez y anótalo junto a la talla. neuri.bots contesta con esa información de tu hoja, en segundos; lo que no sabe, te lo pasa.\n\nLa guía para boutiques está en nuestro Newsroom (link en el perfil).\n\n#boutique #ventaspordm #negocioshispanos",
  "reel_fb": "«¿Cuánto mide de largo?» Mide cada prenda una vez y anótalo en tu hoja. neuri.bots contesta con eso en segundos, aunque estés empacando. Está en nuestro Newsroom (link en el perfil).",
  "tt": "¿te preguntan las medidas por DM? (ejemplo de conversación)"},
 {"k": "h", "slug": "como-apartar-por-mensaje", "tema": "Vender por DM", "reel": "h-apartados", "piezas": True, "fb_sin_link": True,
  "fecha": "Artículo del 21-dic. Carrusel: miércoles 23-dic, 7:23 pm. Imagen: jueves 24-dic, 7:23 pm. Reel: viernes 25-dic, 12:47 pm.",
  "title": "«Te lo aparto» no es un apartado",
  "ig": "«Te lo aparto» no es un apartado si le falta la hora.\n\nAntes de apartar, decide tres cosas: hasta cuándo, si pides anticipo y qué pasa si no llega. Escríbelas en un renglón y úsalas igual con todos.\n\nDejamos 5 respuestas para copiar en nuestro Newsroom (link en el perfil).\n\n#ventaspordm #emprendedoreshispanos #negocioshispanos",
  "fb": "«Te lo aparto» no es un apartado si no dice hasta cuándo. Tres reglas para apartar por mensaje: ponle hora, di si pides anticipo y di qué pasa si no llega. Está en nuestro Newsroom (link en el perfil).",
  "li": "Un apartado sin hora se vuelve un pendiente. Tres reglas para apartar por mensaje: un plazo con hora, decir desde el principio si hay anticipo y qué pasa si la persona no llega.",
  "th": "¿Cuánto tiempo apartas una pieza? Juntamos 5 respuestas para apartar por mensaje.",
  "img_ig": "¿Te pidieron apartar algo y no pasaron? Guarda este mensaje.\n\nAvisa que el apartado se venció, que la pieza volvió a la venta, y deja la puerta abierta para apartarla otra vez (mensaje de ejemplo).\n\nHay 5 respuestas para copiar en nuestro Newsroom (link en el perfil).\n\n#boutique #ventasporinstagram #pequeñosnegocios",
  "img_fb": "¿No pasó por su apartado? Este mensaje avisa que se venció, libera la pieza y deja la puerta abierta. Está en nuestro Newsroom (link en el perfil).",
  "reel_ig": "Mucha gente aparta de noche. Si contestas hasta la mañana, puede que ya le haya escrito a otro vendedor.\n\nneuri.bots contesta el «¿me lo apartas?» en segundos con tu regla de apartado, también de madrugada. En la mañana ves quién apartó.\n\nCómo apartar por mensaje, en nuestro Newsroom (link en el perfil).\n\n#ventaspordm #negocioshispanos #emprendedoreshispanos",
  "reel_fb": "Te piden apartar a la 1 am y contestas a las 9. neuri.bots contesta en segundos con tu regla de apartado, también de madrugada. Está en nuestro Newsroom (link en el perfil).",
  "tt": "¿a qué hora contestas cuando te piden apartar? (ejemplo de conversación)"},
 {"k": "g", "slug": "bot-instagram-con-ia", "tema": "Cómo funciona", "reel": "g-ia", "piezas": True, "fb_sin_link": True,
  "fecha": "Artículo del 20-dic. Carrusel: martes 22-dic, 7:23 pm. Imagen: miércoles 23-dic, 12:47 pm. Reel: jueves 24-dic, 12:47 pm.",
  "title": "Antes de poner un bot, junta estas 3 cosas",
  "ig": "Antes de poner un bot en tus mensajes, junta tres cosas: una hoja con tus precios, tu horario con entregas y formas de pago, y las 5 preguntas que más te hacen.\n\nCon eso listo, tu propia IA te ayuda a armar el asistente.\n\nLa guía está en nuestro Newsroom (link en el perfil).\n\n#ventaspordm #negocioshispanos #emprendedoreshispanos",
  "fb": "¿Vas a poner un bot en tus mensajes? Junta primero tres cosas: una hoja con tus precios, tu horario con entregas y formas de pago, y las 5 preguntas que más te hacen. Está en nuestro Newsroom (link en el perfil).",
  "li": "Un asistente contesta tan bien como la información que le das. Antes de automatizar tus mensajes, junta la lista de precios, el horario con entregas y formas de pago, y las cinco preguntas que más recibes.",
  "th": "¿Usas tu IA para contestar clientes? Hay dos formas: copiar y pegar, o pedirle que te arme un asistente.",
  "img_ig": "Guarda este texto y pégaselo a tu IA antes de pedirle que conteste a un cliente.\n\nLa última frase es la que más te cuida: «Si te falta un dato, dime cuál es y no lo inventes.»\n\nY quita nombres, teléfonos y direcciones antes de pegar un mensaje.\n\nMás en nuestro Newsroom (link en el perfil).\n\n#inteligenciaartificial #atencionalcliente #pequeñosnegocios",
  "img_fb": "Si tu IA te ayuda a contestar clientes, dile de dónde sacar los precios y qué hacer cuando le falte un dato. Aquí está el texto para copiar. Está en nuestro Newsroom (link en el perfil).",
  "reel_ig": "Tu IA escribe la respuesta en segundos. Luego copias, abres el chat y pegas. Una vez por cliente.\n\nTambién le puedes pedir que te arme el asistente: neuri.bots contesta desde tu cuenta con los precios de tu hoja, y nada se prende sin tu sí.\n\nCómo se hace, en nuestro Newsroom (link en el perfil).\n\n#negocioshispanos #ventaspordm #inteligenciaartificial",
  "reel_fb": "Tu IA escribe la respuesta, pero alguien la tiene que pegar. También le puedes pedir que te arme un asistente que conteste desde tu cuenta con los precios de tu hoja. Está en nuestro Newsroom (link en el perfil).",
  "tt": "¿tu IA escribe y tú copias y pegas? (ejemplo de conversación)"},
 {"k": "f", "slug": "agendar-citas-por-instagram", "tema": "Uñas y barberías", "reel": "f-citas", "piezas": True,
  "fecha": "Artículo del 19-dic. Carrusel: domingo 20-dic, 12:47 pm. Reel: domingo 20-dic, 7:23 pm. Imagen: lunes 21-dic, 12:47 pm.",
  "title": "Decir «sí» no agenda la cita",
  "ig": "«¿Tienes lugar el sábado?» Si contestas solo «sí», faltan la hora, el servicio y el precio.\n\nOfrece dos o tres horas libres, da el precio con la duración y, si ya estás lleno, propón otro día y haz una lista.\n\nDejamos 7 mensajes para copiar en nuestro Newsroom (link en el perfil).\n\n#uñas #barberia #negocioshispanos",
  "fb": "Decir «sí» no agenda la cita. Si haces uñas, pestañas o cortes, aquí van 7 mensajes para copiar: ofrecer horas, dar precio, pedir anticipo, confirmar y qué decir cuando ya estás lleno.",
  "li": "En un negocio de citas, contestar «sí, hay lugar» deja pendientes la hora, el servicio y el precio. Juntamos siete mensajes para resolverlo por DM con menos vueltas.",
  "th": "Te escriben «¿tienes lugar el sábado?». ¿Contestas «sí» o contestas con horas? Juntamos 7 mensajes para copiar.",
  "img_ig": "Servicio, día, hora, precio y dirección. Cinco datos en un solo mensaje, y nadie tiene que buscar hacia arriba en el chat.\n\nGuarda esta imagen para tu próxima confirmación (ejemplo con datos inventados).\n\nHay 7 mensajes para copiar en nuestro Newsroom (link en el perfil).\n\n#uñas #pestañas #barberia",
  "img_fb": "Una confirmación de cita completa lleva cinco datos: servicio, día, hora, precio y dirección. Aquí está el mensaje para copiar, junto con otros seis para agendar por DM.",
  "reel_ig": "Seis mensajes y todavía sin cita. ¿Te suena?\n\nOfrece tus horas libres desde la primera respuesta. Y si tienes las manos ocupadas, neuri.bots las ofrece y aparta la que escojan (la agenda viene en el plan Pro).\n\nLa guía está en nuestro Newsroom (link en el perfil).\n\n#barberia #uñas #citas",
  "reel_fb": "Seis mensajes y todavía sin cita. Ofrece tus horas libres desde la primera respuesta, o deja que neuri.bots lo haga mientras trabajas (la agenda viene en el plan Pro). La guía, con 7 mensajes para copiar:",
  "tt": "¿cuántos mensajes te toma agendar una cita? (ejemplo con datos inventados)"},
 {"k": "e", "slug": "mensajes-whatsapp-business", "tema": "Vender por DM", "reel": "e-mensajes", "piezas": True,
  "fecha": "Artículo del 18-dic. Imagen: lunes 21-dic, 7:23 pm. Reel: martes 22-dic, 12:47 pm. Carrusel: jueves 24-dic, 9:13 am.",
  "title": "«En breve te atendemos» no es un precio",
  "ig": "«Gracias por escribirnos, en breve te atendemos.» Tu cliente preguntó un precio y se quedó igual.\n\nTu mensaje automático puede pedir la foto, la talla o el día. Y si ya cerraste, puede decir a qué hora contestas.\n\nDejamos 8 mensajes para copiar en nuestro Newsroom (link en el perfil).\n\n#ventaspordm #emprendedoreshispanos #negocioshispanos",
  "fb": "«En breve te atendemos» no es un precio. Escribimos 8 mensajes para copiar: bienvenida, ausencia y las respuestas que más repites. Cámbiales el nombre, el horario y los precios, y listo.",
  "li": "El mensaje automático de muchos negocios saluda y no pregunta nada. Si pide el dato que falta (foto, talla, día), la plática ya va adelantada cuando contestas. Juntamos ocho ejemplos para copiar.",
  "th": "¿Qué dice tu mensaje automático cuando ya cerraste? Juntamos 8 para copiar.",
  "img_ig": "Son las 11:42 pm y alguien te escribe. Si tu mensaje dice a qué hora contestas, esa persona sabe cuándo volver.\n\nDi cuándo abres, pide la pregunta y pon una hora que sí vayas a cumplir.\n\nHay 8 mensajes para copiar en nuestro Newsroom (link en el perfil).\n\n#atencionalcliente #emprendedoreshispanos #pequeñosnegocios",
  "img_fb": "¿Qué dice tu mensaje automático cuando ya cerraste? Di cuándo abres, pide la pregunta y pon una hora que sí vayas a cumplir. Aquí van 8 mensajes para copiar.",
  "reel_ig": "Te preguntan cuánto cuesta y tu mensaje automático contesta «en breve te atendemos».\n\nCámbialo por uno que pida la foto, la talla o el día.\n\nHay 8 para copiar en nuestro Newsroom (link en el perfil).\n\n#ventaspordm #negocioshispanos #atencionalcliente",
  "reel_fb": "Tu cliente preguntó un precio y recibió «en breve te atendemos». Tres cambios para que tu mensaje automático adelante la venta, y 8 ejemplos para copiar.",
  "tt": "¿qué dice tu mensaje automático? (ejemplo de conversación)"},
 {"k": "d", "slug": "como-responder-regateo", "tema": "Vender por DM", "reel": "d-regateo", "solo_reel": True, "fecha": "Artículo del 17-dic. Aprobado el 17-dic y programado para el viernes 25-dic.",
  "title": "«¿Cuánto es lo menos?»",
  "ig": "Le bajas 20 % al precio y tu ganancia se va a la mitad. Haz la cuenta antes de contestar «¿cuánto es lo menos?» (ejemplo con números inventados: lo vendes en US$50 y te cuesta US$30).\n\nSi vas a bajar, que sea a cambio de algo: dos piezas, pago hoy, recoger en persona.\n\nDejamos 6 respuestas para copiar en nuestro Newsroom (link en el perfil).\n\n#ventaspordm #emprendedoreshispanos #negocioshispanos",
  "fb": "«¿Cuánto es lo menos?» Antes de contestar, haz la cuenta: si vendes en US$50 algo que te cuesta US$30 y lo dejas en US$40, tu ganancia se va a la mitad (ejemplo con números inventados). Aquí van 6 respuestas para copiar.",
  "li": "Un descuento de 20 % puede llevarse la mitad de tu ganancia. Ejemplo con números inventados: precio de US$50, costo de US$30. Escribimos seis respuestas para cuando un cliente pide descuento por mensaje, y qué decidir antes de mandarlas.",
  "th": "¿Qué contestas cuando te escriben «cuánto es lo menos»? Juntamos 6 respuestas para copiar.",
  "tt": "¿y tú qué contestas cuando te dicen «cuánto es lo menos»? (números de ejemplo)"},
 {"k": "a", "slug": "manychat-precios-2026", "tema": "Comparativa", "reel": "a-precios",
  "title": "Precio fijo vs. cobro por contacto",
  "ig": "Hay bots que cobran por cada persona que te escribe en el mes. El mes que un reel pega, la factura sube.\n\nCon neuri.bots pagas US$49 al mes, precio fijo, aunque te escriban 6,000.\n\nLa comparación completa, con fuentes y fecha, está en nuestro Newsroom (link en el perfil).\n\n#ventasporinstagram #emprendedoreshispanos #pequeñosnegocios",
  "fb": "¿Tu bot te cobra más cuando te va bien? Hay bots que cobran por cada contacto activo del mes. Hicimos las cuentas de un mes viral (ejemplo con números inventados) contra el precio fijo de neuri.bots.",
  "li": "Cuando un bot cobra por contacto activo, un mes viral se vuelve un mes caro. Explicamos cómo funciona ese cobro y por qué neuri.bots tiene precio fijo por negocio.",
  "tt": "tu mes viral no debería costarte más 👀 la comparación completa: neuri.tech › Newsroom"},
 {"k": "b", "slug": "palabras-clave-vs-ia", "tema": "Cómo funciona", "reel": "b-palabras",
  "title": "Tus clientes no escriben «PRECIO»",
  "ig": "«cuanto sale», «precio?», «how much», «💰?»… la misma pregunta escrita de 20 formas. Un bot de palabras clave solo entiende una.\n\nneuri.bots lee el mensaje completo y contesta con tu información, en segundos. Lo que no sabe, te lo pasa a ti.\n\nLee el artículo en nuestro Newsroom (link en el perfil).\n\n#ventaspordm #emprendedoreshispanos #atencionalcliente",
  "fb": "Tus clientes no escriben «PRECIO». Escriben «oye cuanto sale el de la foto y si lo mandan a Houston?». Así es como un bot de palabras clave pierde la venta, y cómo la gana una IA que entiende.",
  "li": "Los bots de palabras clave esperan la palabra exacta. La gente escribe con faltas, en spanglish y con tres preguntas en un mensaje. Por qué eso cuesta ventas y cómo lo resuelve neuri.bots.",
  "tt": "nadie escribe «PRECIO» 😅 así contesta una IA que sí entiende"},
 {"k": "c", "slug": "comentarios-tiktok-automaticos", "tema": "TikTok", "reel": "c-tiktok",
  "title": "Comentarios de TikTok en automático, sin riesgo",
  "ig": "En TikTok, la pregunta «¿cuánto?» casi nunca llega por DM. Llega en los comentarios, frente a todos.\n\nneuri.bots ya contesta comentarios de TikTok con tu precio real. Y te dejamos 5 reglas para no poner tu cuenta en riesgo.\n\nGuía completa en nuestro Newsroom (link en el perfil).\n\n#ventasporredes #negocioshispanos #emprendedoreshispanos",
  "fb": "312 comentarios y cada uno es una venta esperando. Cómo contestar comentarios de TikTok en automático sin poner tu cuenta en riesgo: qué herramientas lo hacen hoy y 5 buenas prácticas.",
  "li": "En TikTok la venta empieza en los comentarios. Revisamos qué herramientas los contestan hoy y dejamos 5 buenas prácticas para automatizar sin arriesgar la cuenta.",
  "tt": "312 comentarios… ¿cuántos contestaste? 👀"},
]

cards = ""
for a in ART:
    k = a["k"]
    slides = "".join(f'<figure><img src="img/{k}-car-{i}.jpg" alt="Carrusel {a["title"]}, lámina {i} de 5" loading="lazy"></figure>' for i in range(1, 6))
    caps = [("Instagram (carrusel, imagen y reel)", a["ig"], "Link en el perfil al Newsroom + historia con sticker de link a " + utm(a["slug"], "instagram", "historia")),
            ("Facebook", a["fb"], utm(a["slug"], "facebook", "post")),
            ("LinkedIn", a["li"], utm(a["slug"], "linkedin", "post")),
            *([("Threads", a["th"], utm(a["slug"], "threads", a["reel"]))] if a.get("th") else []),
            *([("TikTok (reel)", a["tt"], "Sin link: TikTok no lo permite en el texto y la regla de Neuri es no mandar links en comentarios.")])]
    if a.get("piezas"):  # un artículo → carrusel, imagen y reel, cada uno con su texto y su UTM
        perfil = lambda p: "Link en el perfil al Newsroom"
        caps = [("Carrusel · Instagram", a["ig"], perfil("car")), ("Carrusel · Facebook", a["fb"], utm(a["slug"], "facebook", f"{k}-car")),
                ("Imagen · Instagram", a["img_ig"], perfil("img")), ("Imagen · Facebook", a["img_fb"], utm(a["slug"], "facebook", f"{k}-img")),
                ("Reel · Instagram", a["reel_ig"], perfil("reel")), ("Reel · Facebook", a["reel_fb"], utm(a["slug"], "facebook", f"{k}-reel")),
                ("Reel · TikTok", a["tt"], "Sin link."),
                ("LinkedIn", a["li"], utm(a["slug"], "linkedin", f"{k}-car")), ("Threads", a["th"], utm(a["slug"], "threads", f"{k}-car"))]
    if a.get("fb_sin_link_solo"):  # solo las piezas que salen hasta el 31-dic van sin link en Facebook
        sin = {"car": "Carrusel", "img": "Imagen", "reel": "Reel"}
        caps = [(n, t, "Sin link hasta el 31-dic.") if "Facebook" in n and n.split(" · ")[0] in [sin[x] for x in a["fb_sin_link_solo"]] else (n, t, l) for n, t, l in caps]
    if a.get("fb_sin_link"):  # hasta el 31-dic-2026: la página ya usó sus 8 links del mes
        caps = [(n, t, "Sin link hasta el 31-dic.") if "Facebook" in n else (n, t, l) for n, t, l in caps]
    if a.get("fb_nota"):  # sin link en Facebook cuando el tope de 8 links del mes ya está lleno
        caps = [(n, t, a["fb_nota"]) if "Facebook" in n else (n, t, l) for n, t, l in caps]
    if a.get("solo_reel"):  # una pieza por día (regla 9b): solo el reel, con utm_content = pieza
        caps = [(n.replace("Instagram (carrusel, imagen y reel)", "Instagram (reel)"), t,
                 l.replace("utm_content=post", "utm_content=" + a["reel"]).replace("utm_content=historia", "utm_content=" + a["reel"] + "-historia")) for n, t, l in caps]
    capsh = "".join(f'<div class="cap"><h4>{E(n)}</h4><p>{E(t).replace(chr(10), "<br>")}</p><p class="lk">{E(l)}</p></div>' for n, t, l in caps)
    if a.get("solo_reel"):
        cards += f"""
<section class="art">
  <div class="hd"><span class="tag">{E(a["tema"])}</span><h2>{E(a["title"])}</h2>
  <a href="{U}{a["slug"]}/">Leer el artículo</a></div>
  <small>{E(a["fecha"])}</small>
  <div class="row" style="max-width:300px;margin-top:14px"><div class="reel"><video src="video/{a["reel"]}.mp4" poster="video/{a["reel"]}.jpg" controls playsinline preload="none"></video><small>Reel 9:16 · 15 s · con sonido</small></div></div>
  <h3>Textos y links por red</h3>
  <div class="caps">{capsh}</div>
</section>"""
        continue
    cards += f"""
<section class="art">
  <div class="hd"><span class="tag">{E(a["tema"])}</span><h2>{E(a["title"])}</h2>
  <a href="{U}{a["slug"]}/">Leer el artículo</a></div>
  {f'<small style="margin:0 0 14px">{E(a["fecha"])}</small>' if a.get("fecha") else ""}
  <div class="row">
    <div class="reel"><video src="video/{a["reel"]}.mp4" poster="video/{a["reel"]}.jpg" controls playsinline preload="none"></video><small>Reel 9:16 · 15 s · con sonido</small></div>
    <div class="one"><img src="img/{k}-img-1.jpg" alt="Imagen {a["title"]}" loading="lazy"><small>Imagen 4:5</small></div>
  </div>
  <h3>Carrusel · 5 láminas</h3>
  <div class="car" tabindex="0" aria-label="Carrusel {E(a["title"])}">{slides}</div>
  <h3>Textos y links por red</h3>
  <div class="caps">{capsh}</div>
</section>"""

page = f"""<title>Contenido del Newsroom</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="claude:search" content="Vista previa del contenido para redes sociales hecho a partir de los artículos del Newsroom de neuri.bots: reels verticales, imágenes y carruseles con sus textos y links por red. Galería para revisar y aprobar publicaciones de Instagram, Facebook, LinkedIn y TikTok.">
<style>
@font-face{{font-family:Geist;src:url(fonts/geist-latin-wght.woff2) format("woff2");font-weight:100 900}}
:root{{color-scheme:light dark;--bg:light-dark(#F6F4EE,#0C1210);--card:light-dark(#fff,#141c19);--ink:light-dark(#05080D,#EEF2EF);--muted:light-dark(#56635C,#A7B3AC);--line:light-dark(#E1E3DC,#24302B);--acc:light-dark(#0B5E3A,#8FE0B4)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{background:var(--bg);color:var(--ink);font:16px/1.55 Geist,system-ui,sans-serif;overflow-x:clip;margin:0}}
.band{{padding-block:clamp(28px,4vw,56px);padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}}
.hero{{background:#0B5E3A;color:#fff;margin-top:calc(-1*env(safe-area-inset-top,0px));padding-top:calc(env(safe-area-inset-top,0px) + 3rem)}}
.hero h1{{font-size:clamp(32px,5vw,52px);line-height:1.05;letter-spacing:-.035em;margin:0 0 14px;max-width:18ch}}
.hero p{{max-width:62ch;margin:0 0 10px;color:#DCEBE2}}
.hero .strip{{display:flex;gap:12px;margin-top:26px;overflow-x:auto;padding-bottom:6px}}
.hero .strip img,.hero .strip video{{height:220px;border-radius:14px;flex:none}}
.wrap{{max-width:1240px;margin:0 auto}}
.art{{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:clamp(18px,3vw,32px);margin-bottom:28px}}
.hd{{display:flex;flex-wrap:wrap;align-items:baseline;gap:8px 16px;margin-bottom:18px}}
.hd h2{{font-size:clamp(24px,3vw,34px);letter-spacing:-.03em;line-height:1.1;margin:0;flex:1 1 320px}}
.hd a{{color:var(--acc);font-weight:600}}
.tag{{font-size:13px;font-weight:500;color:#0B5E3A;background:#E3EFE7;border-radius:999px;padding:3px 10px}}
.row{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:18px;max-width:760px}}
.row video,.row img{{width:100%;border-radius:16px;display:block;background:#0B5E3A}}
small{{display:block;color:var(--muted);font-size:13px;margin-top:6px}}
h3{{font-size:17px;margin:28px 0 10px}}
.car{{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:8px}}
.car figure{{margin:0;flex:0 0 min(78%,300px);scroll-snap-align:start}}
.car img{{width:100%;border-radius:12px;display:block}}
.caps{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:14px}}
.cap{{border:1px solid var(--line);border-radius:14px;padding:16px}}
.cap h4{{margin:0 0 8px;font-size:15px}}.cap p{{margin:0 0 8px;font-size:15px}}
.cap .lk{{font-size:13px;color:var(--muted);overflow-wrap:anywhere;margin:0}}
.notes{{max-width:760px}}.notes li{{margin-bottom:8px}}
:focus-visible{{outline:3px solid var(--acc);outline-offset:3px}}
</style>
<header class="band hero"><div class="wrap">
<h1>Contenido del Newsroom</h1>
<p>Desde el 18-dic las piezas salen sin aprobación: cada artículo se convierte en un carrusel, una imagen y un reel, y se programan solos. Todas llevan al artículo con su link de seguimiento.</p>
<p>Estilo aprobado el 5-dic: verde de marca, Geist y un objeto de producto (recibo, celular, comentarios). Ejemplos y precios con su leyenda y fecha.</p>
<div class="strip"><img src="img/r-car-1.jpg" alt=""><img src="img/q-car-1.jpg" alt=""><img src="img/p-car-1.jpg" alt=""><img src="img/n-car-1.jpg" alt=""><img src="img/m-car-1.jpg" alt=""><img src="img/l-car-1.jpg" alt=""><img src="img/k-car-1.jpg" alt=""><img src="img/j-car-1.jpg" alt=""><img src="img/i-car-1.jpg" alt=""><img src="img/h-car-1.jpg" alt=""><img src="img/g-car-1.jpg" alt=""><img src="img/f-car-1.jpg" alt=""><img src="img/e-car-1.jpg" alt=""><img src="video/d-regateo.jpg" alt=""><img src="img/a-car-1.jpg" alt=""><img src="img/b-car-1.jpg" alt=""><img src="img/c-car-1.jpg" alt=""><img src="video/a-precios.jpg" alt=""><img src="video/b-palabras.jpg" alt=""><img src="video/c-tiktok.jpg" alt=""></div>
</div></header>
<main class="band"><div class="wrap">
{cards}
<section class="notes"><h3>Cómo se liga cada pieza al artículo</h3><ul>
<li>Facebook, LinkedIn y Threads: link directo al artículo en el texto, con UTM para medir en PostHog.</li>
<li>Instagram: «link en el perfil» al Newsroom y una historia con sticker de link a cada artículo.</li>
<li>TikTok: sin links. El texto nombra neuri.tech › Newsroom.</li>
<li>Sin riesgo legal: las piezas de redes no nombran a ninguna otra marca ni muestran precios de terceros; las comparaciones con nombre viven solo en los artículos, con fuente y fecha. Los ejemplos dicen «números inventados» o «ejemplo de conversación». Sin testimonios ni promesas de resultados.</li>
<li>Sonido de los reels: efectos de sonido en cada acción. No hay música: en este entorno no hay biblioteca de música con licencia.</li>
</ul></section>
</div></main>
"""
(D / "index.html").write_text(page, encoding="utf-8")
print("ok")
