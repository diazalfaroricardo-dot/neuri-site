#!/usr/bin/env python3
"""seo-pseo-giros (bots, 22-dic): páginas por giro de neuri.bots ES/EN como VISTA PREVIA.

Toma como plantilla /sigue-disponible/comida/ y /en/still-available/food/ (el diseño de hoy) y escribe
8 giros nuevos con noindex, sin sitemap y sin enlaces desde páginas publicadas. Para publicar (con el
«sí» de Ricardo): quitar ROBOTS, correr scripts/seo.py (sitemap) y enlazar desde el menú y «También
funciona para». Solo funciones que ya promete la landing; ejemplos con negocios inventados y rotulados
«EJEMPLO». Idempotente: python3 scripts/seo-bots-giros.py
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FECHA = "2026-12-22"
FECHA_ES = "22 de diciembre de 2026"
FECHA_EN = "December 22, 2026"
ROBOTS = '<meta name="robots" content="noindex, nofollow">'
JS_VER = "giros1222"

CANALES_ES = ("¿Qué canales contesta?", "Instagram, Messenger y WhatsApp, y también los comentarios de TikTok. Los mensajes de texto (SMS) llegan pronto: no cuentes con ellos si te das de alta hoy.")
CANALES_EN = ("Which channels does it answer?", "Instagram, Messenger and WhatsApp, plus TikTok comments. Text messages (SMS) are coming soon, so don’t count on them if you sign up today.")
HOJA_ES = ("¿De dónde saca mis productos y precios?", "De tu hoja de productos: pones cada pieza con su precio y la cambias cuando quieras. Si algo no está en tu hoja o no lo sabe, no lo inventa: te lo pasa a ti.")
HOJA_EN = ("Where does it get my products and prices?", "From your product sheet: you list each item with its price and update it whenever you want. If something isn’t on your sheet or it doesn’t know, it doesn’t make it up: it passes it to you.")
CAL_ES = ("¿Qué calendarios puedo conectar?", "Google Calendar y Cal.com. También puedes usar solo la agenda de Mi asistente, sin conectar ninguno. La agenda de citas es parte del plan Pro.")
CAL_EN = ("Which calendars can I connect?", "Google Calendar and Cal.com. You can also skip both and use the booking calendar in My assistant. Appointment booking is part of the Pro plan.")
PED_ES = ("¿Cómo me llegan los pedidos?", "Cada pedido te llega por correo y a «Pedidos de hoy» en Mi asistente, con el día y la hora en que lo recogen. Lo marcas Preparando, Listo o Entregado.")
PED_EN = ("How do orders reach me?", "Every order reaches you by email and in “Today’s orders” in My assistant, with the day and time they’ll pick it up. You mark it Preparing, Ready or Delivered.")
REEMB_ES = ("¿Me devuelven mi dinero?", "Sí. Si lo pides dentro de los 7 días después de tu primer cobro, te devolvemos ese pago completo a la misma tarjeta. Después no se devuelven meses a medias, salvo que la ley diga otra cosa.")
REEMB_EN = ("Can I get a refund?", "Yes. If you ask within 7 days of your first charge, we refund that payment in full to the same card. After that, partial months aren’t refunded, unless the law says otherwise.")
CANC_ES = ("¿Cómo cancelo neuri.bots?", "Desde Mi asistente, en un par de clics. Si cancelas antes del día 8, no pagas nada. Si ya pagaste, sigue funcionando hasta que termine ese mes.")
CANC_EN = ("How do I cancel neuri.bots?", "From My assistant, in a couple of clicks. Cancel before day 8 and you pay nothing. If you already paid, it keeps working until the end of that month.")

# «Lo que debes saber» por tipo (textos que ya están en las páginas publicadas de comida y citas).
META_ES = "Se conecta con la API oficial de Meta, ya aprobada: conectas tu Instagram, Facebook o WhatsApp desde Mi asistente."
META_EN = "It connects through Meta’s official API, already approved: connect your Instagram, Facebook or WhatsApp from My assistant."
SABER = {
    "venta": (["Contesta con lo que tienes en tu hoja de productos. Si una pieza se vende, la marcas como vendida y deja de ofrecerla.",
               "Lo que necesita tu decisión, como un descuento o una oferta, te llega por correo y a Mi asistente. Tú decides el precio.", META_ES],
              ["It answers with what’s on your product sheet. When an item sells, you mark it sold and it stops offering it.",
               "Anything that needs your call, like a discount or an offer, reaches you by email and in My assistant. You set the price.", META_EN]),
    "cita": (["Te avisamos por correo de cada cita nueva, cambiada o cancelada, y tú también apuntas citas a mano en Mi asistente.",
              "Los recordatorios salen por Instagram, Messenger o WhatsApp dentro de las 24 h que Meta permite tras el último mensaje de tu cliente.",
              "La agenda de citas es parte del plan Pro. Conectas Google Calendar o Cal.com, o usas solo la agenda de Mi asistente."],
             ["We email you about every new, changed or canceled appointment, and you can add appointments by hand in My assistant.",
              "Reminders go out on Instagram, Messenger or WhatsApp within the 24 hours Meta allows after your client’s last message.",
              "Appointment booking is part of the Pro plan. Connect Google Calendar or Cal.com, or just use the calendar in My assistant."]),
    "pedido": (["Cada pedido te llega por correo y a «Pedidos de hoy» en Mi asistente: Preparando, Listo, Entregado.",
                "El aviso «listo» sale por Instagram, Messenger o WhatsApp dentro de las 24 h que Meta permite.", META_ES],
               ["Every order reaches you by email and in “Today’s orders” in My assistant: Preparing, Ready, Delivered.",
                "The “ready” alert goes out on Instagram, Messenger or WhatsApp within the 24 hours Meta allows.", META_EN]),
}
STAT = {"venta": ("Apartados", "On hold"), "cita": ("Citas agendadas", "Booked"), "pedido": ("Pedidos", "Orders")}
FAQ = {"venta": ([CANALES_ES, HOJA_ES, REEMB_ES, CANC_ES], [CANALES_EN, HOJA_EN, REEMB_EN, CANC_EN]),
       "cita": ([CANALES_ES, CAL_ES, REEMB_ES, CANC_ES], [CANALES_EN, CAL_EN, REEMB_EN, CANC_EN]),
       "pedido": ([CANALES_ES, PED_ES, REEMB_ES, CANC_ES], [CANALES_EN, PED_EN, REEMB_EN, CANC_EN])}

# Funciones aprobadas que se repiten (mismo texto que comida/citas publicadas).
F_APARTA_ES = ("Aparta a su nombre", "Cuando te dicen «apártamelo», lo aparta hasta la hora que tú decides y te queda anotado en Mi asistente.")
F_APARTA_EN = ("Holds it under their name", "When they say “hold it for me”, it holds it until the time you choose and logs it in My assistant.")
F_ENVIO_ES = ("Envíos y pagos, a tu manera", "Contesta cuánto cuesta el envío, dónde entregas y qué pagos aceptas, con tus datos.")
F_ENVIO_EN = ("Shipping and payment, your way", "Answers what shipping costs, where you deliver and which payments you take, with your details.")
F_ETIQ_ES = ("Etiqueta a tus compradores", "Cada plática queda marcada en Mi asistente: preguntó precio, apartó o te espera a ti.")
F_ETIQ_EN = ("Tags your buyers", "Every chat gets a tag in My assistant: asked the price, put on hold, or waiting for you.")
F_HORAS_ES = ("Ofrece horarios libres", "Cuando preguntan si hay lugar, ofrece 3 horarios de tu agenda y aparta el que elijan. No ofrece uno que ya tenga cita.")
F_HORAS_EN = ("Offers open times", "When someone asks for an opening, it offers 3 times from your schedule and holds the one they pick. It doesn’t offer a slot that already has an appointment.")
F_RECU_ES = ("Recuerda la cita", "Le recuerda la cita a tu cliente un día antes y el mismo día, por el mismo chat.")
F_RECU_EN = ("Reminds them", "Reminds your client the day before and the same day, in the same chat.")
F_CAMB_ES = ("Cambios y lista de espera", "Cambian o cancelan por chat. Si el día está lleno, los anota y les ofrece el lugar que se libere.")
F_CAMB_EN = ("Changes and waitlist", "They reschedule or cancel by chat. If the day is full, it adds them to a waitlist and offers them the spot that opens up.")
F_ANTI_ES = ("Anticipo con tu link", "Si quieres, pide anticipo con tu propio link de pago. El dinero va directo a ti y tú marcas cuando llegó.")
F_ANTI_EN = ("Deposit with your link", "If you want, ask for a deposit with your own payment link. The money goes straight to you; you mark when it arrives.")

GIROS = [
    dict(es="boutiques", en="boutiques", giro="ropa", tipo="venta",
         crumb=("Boutiques y ropa", "Boutiques & clothing"),
         title=("neuri.bots para boutiques — Bot de Instagram para tu tienda de ropa", "neuri.bots for boutiques — Instagram bot for your clothing store"),
         desc=("Bot de Instagram, Messenger y WhatsApp para boutiques: contesta tallas, colores y precios con tu hoja de productos y aparta la pieza. Desde $49 USD/mes.",
               "Instagram, Messenger and WhatsApp bot for boutiques: answers sizes, colors and prices from your product sheet and holds the item. From $49/month."),
         h1=("«¿Lo tienes en talla M?» <em>Contestado y apartado.</em>", "“Do you have it in a medium?” <em>Answered and on hold.</em>"),
         lead=("Vestidos, blusas, jeans: neuri.bots contesta tallas, colores y precios con tu hoja de productos, y aparta la pieza a nombre de tu clienta. Tú sigues atendiendo.",
               "Dresses, tops, jeans: neuri.bots answers sizes, colors and prices from your product sheet, and puts the item on hold under your customer’s name. You keep serving the shop."),
         cta=("Quiero mi asistente para mi boutique", "Get my boutique assistant"),
         negocio=("Boutique Valeria", "Ropa de mujer · hoy", "Boutique Valeria", "Women’s clothing · today"), stats=(38, 6, 2),
         feed=([["ig", "Paola R.", "PR", "#F7B48C", "10:12 pm", "¿El vestido verde lo tienes en talla M?", "Sí, el vestido verde sigue en talla M. Cuesta $38. ¿Te lo aparto?", "ok", "1.9"],
                ["ig", "Paola R.", "PR", "#F7B48C", "10:13 pm", "Sí, apártamelo porfa", "Listo, quedó apartado a tu nombre hasta mañana a las 6 pm.", "ap", "2.0"],
                ["ms", "Diana G.", "DG", "#8FE0B4", "8:40 am", "¿Hacen envíos a Tucson?", "Sí. El envío a Tucson sale en $6 y llega en 2 días hábiles.", "ok", "1.8"],
                ["ig", "Lucía M.", "LM", "#F2C14E", "9:05 am", "¿Me lo dejas en $25 si me llevo dos?", "Eso lo decide Valeria. Le paso tu mensaje.", "ti", "1.6"]],
               [["ig", "Paola R.", "PR", "#F7B48C", "10:12 pm", "Do you have the green dress in a medium?", "Yes, the green dress is still available in medium. It’s $38. Want me to hold it?", "ok", "1.9"],
                ["ig", "Paola R.", "PR", "#F7B48C", "10:13 pm", "Yes, please hold it", "Done, it’s on hold under your name until 6 pm tomorrow.", "ap", "2.0"],
                ["ms", "Diana G.", "DG", "#8FE0B4", "8:40 am", "Do you ship to Tucson?", "Yes. Shipping to Tucson is $6 and takes 2 business days.", "ok", "1.8"],
                ["ig", "Lucy M.", "LM", "#F2C14E", "9:05 am", "Would you do $25 if I take two?", "Valeria decides that. I’ll pass her your message.", "ti", "1.6"]]),
         feat=([("Tu ropa, en tu hoja", "Pones cada pieza con su precio, tallas y colores en tu hoja de productos. Contesta con lo que tú tienes anotado."), F_APARTA_ES, F_ENVIO_ES,
                ("Descuentos, para ti", "Si piden rebaja o hacen una oferta, no promete nada: te lo pasa para que tú decidas."), F_ETIQ_ES],
               [("Your clothes, on your sheet", "You list each item with its price, sizes and colors on your product sheet. It answers with what you’ve written down."), F_APARTA_EN, F_ENVIO_EN,
                ("Discounts go to you", "If they ask for a deal or make an offer, it promises nothing: it passes it to you to decide."), F_ETIQ_EN])),
    dict(es="celulares", en="phones", giro="bazar", tipo="venta",
         crumb=("Celulares y accesorios", "Phones & accessories"),
         title=("neuri.bots para celulares — Bot de Instagram para tu tienda de celulares", "neuri.bots for phone stores — Instagram bot for your cell phone shop"),
         desc=("Bot de Instagram, Messenger y WhatsApp para tiendas de celulares: contesta modelos, precios y si sigue disponible, y aparta el equipo. Desde $49 USD/mes.",
               "Instagram, Messenger and WhatsApp bot for phone stores: answers models, prices and whether it’s still available, and holds the phone. From $49/month."),
         h1=("«¿Todavía tienes el de 128 GB?» <em>Contestado en segundos.</em>", "“Do you still have the 128 GB one?” <em>Answered in seconds.</em>"),
         lead=("Equipos nuevos y seminuevos, fundas, cargadores: neuri.bots contesta modelo, precio y si sigue disponible con tu hoja de productos, y aparta el equipo para quien lo pide.",
               "New and pre-owned phones, cases, chargers: neuri.bots answers model, price and whether it’s still available from your product sheet, and holds the phone for whoever asks."),
         cta=("Quiero mi asistente para mi tienda", "Get my phone store assistant"),
         negocio=("Cel Center Rubén", "Celulares y accesorios · hoy", "Ruben’s Cell Center", "Phones & accessories · today"), stats=(46, 5, 3),
         feed=([["ig", "Jorge L.", "JL", "#8FE0B4", "9:48 pm", "¿Todavía tienes el de 128 GB negro?", "Sí, sigue disponible el de 128 GB en negro. Cuesta $320. ¿Te lo aparto?", "ok", "2.0"],
                ["ms", "Karen P.", "KP", "#F2C14E", "9:55 pm", "Apártame la funda transparente, paso mañana", "Listo, quedó apartada a tu nombre hasta mañana a las 7 pm.", "ap", "1.9"],
                ["ig", "Mario S.", "MS", "#F7B48C", "8:12 am", "¿Me tomas mi teléfono a cuenta?", "Eso lo ve Rubén directamente. Ya le pasé tu mensaje.", "ti", "1.7"],
                ["ms", "Ana V.", "AV", "#C5D2CB", "8:30 am", "¿Qué formas de pago aceptan?", "Aceptamos efectivo, tarjeta y Zelle en la tienda.", "ok", "1.5"]],
               [["ig", "George L.", "GL", "#8FE0B4", "9:48 pm", "Do you still have the black 128 GB one?", "Yes, the black 128 GB is still available. It’s $320. Want me to hold it?", "ok", "2.0"],
                ["ms", "Karen P.", "KP", "#F2C14E", "9:55 pm", "Hold the clear case for me, I’ll come by tomorrow", "Done, it’s on hold under your name until 7 pm tomorrow.", "ap", "1.9"],
                ["ig", "Mario S.", "MS", "#F7B48C", "8:12 am", "Will you take my phone as a trade-in?", "Ruben handles that himself. I already passed him your message.", "ti", "1.7"],
                ["ms", "Ana V.", "AV", "#C5D2CB", "8:30 am", "What payment methods do you take?", "We take cash, card and Zelle in the store.", "ok", "1.5"]]),
         feat=([("Modelo, capacidad y precio", "Pones cada equipo en tu hoja de productos con su capacidad, color y precio. Contesta con eso, sin inventar."), F_APARTA_ES,
                ("Lo que tú decides, te llega", "Equipos a cuenta, descuentos o reparaciones con cotización: no promete nada, te lo pasa."),
                ("Horario y ubicación", "Contesta a qué hora abres y dónde estás, aunque te escriban de madrugada."), F_ETIQ_ES],
               [("Model, storage and price", "You list each phone on your product sheet with its storage, color and price. It answers with that, no guessing."), F_APARTA_EN,
                ("Your calls come to you", "Trade-ins, discounts or repair quotes: it promises nothing and passes them to you."),
                ("Hours and location", "Answers when you open and where you are, even when they message at 2 am."), F_ETIQ_EN])),
    dict(es="muebles", en="furniture", giro="bazar", tipo="venta",
         crumb=("Mueblerías", "Furniture stores"),
         title=("neuri.bots para mueblerías — Bot de Instagram para tu tienda de muebles", "neuri.bots for furniture stores — Instagram bot for your furniture shop"),
         desc=("Bot de Instagram, Messenger y WhatsApp para mueblerías: contesta medidas, precios y entregas con tu hoja de productos y aparta el mueble. Desde $49 USD/mes.",
               "Instagram, Messenger and WhatsApp bot for furniture stores: answers sizes, prices and delivery from your product sheet and holds the piece. From $49/month."),
         h1=("«¿Cuánto mide el sillón?» <em>Contestado con tus medidas.</em>", "“How big is the sofa?” <em>Answered with your measurements.</em>"),
         lead=("Salas, comedores, recámaras: neuri.bots contesta medidas, precio y costo de entrega con tu hoja de productos, aparta el mueble y, con Pro, agenda la entrega.",
               "Sofas, dining sets, bedroom sets: neuri.bots answers measurements, price and delivery cost from your product sheet, holds the piece and, with Pro, books the delivery."),
         cta=("Quiero mi asistente para mi mueblería", "Get my furniture store assistant"),
         negocio=("Muebles Ochoa", "Salas y comedores · hoy", "Ochoa Furniture", "Sofas & dining · today"), stats=(33, 4, 2),
         feed=([["ig", "Sandra T.", "ST", "#F2C14E", "11:05 pm", "¿Cuánto mide el sillón gris de 3 plazas?", "Mide 2.10 m de largo y 90 cm de fondo. Cuesta $640. ¿Te lo aparto?", "ok", "2.2"],
                ["ms", "Raúl M.", "RM", "#8FE0B4", "7:50 am", "¿Cuánto cobran por llevarlo a Mesa?", "La entrega a Mesa sale en $45 y se agenda de martes a sábado.", "ok", "1.9"],
                ["ig", "Sandra T.", "ST", "#F2C14E", "8:02 am", "Apártamelo, paso el sábado", "Listo, quedó apartado a tu nombre hasta el sábado a las 5 pm.", "ap", "2.1"],
                ["ms", "Hogar Lumen", "HL", "#F7B48C", "8:20 am", "¿Nos hacen precio por 10 comedores?", "Un pedido de ese tamaño lo ve el señor Ochoa. Ya le pasé tu mensaje.", "ti", "1.7"]],
               [["ig", "Sandra T.", "ST", "#F2C14E", "11:05 pm", "How big is the gray 3-seat sofa?", "It’s 83 in long and 35 in deep. It’s $640. Want me to hold it?", "ok", "2.2"],
                ["ms", "Ralph M.", "RM", "#8FE0B4", "7:50 am", "How much to deliver it to Mesa?", "Delivery to Mesa is $45, booked Tuesday to Saturday.", "ok", "1.9"],
                ["ig", "Sandra T.", "ST", "#F2C14E", "8:02 am", "Hold it, I’ll come by Saturday", "Done, it’s on hold under your name until 5 pm Saturday.", "ap", "2.1"],
                ["ms", "Lumen Home", "LH", "#F7B48C", "8:20 am", "Can you do a price for 10 dining sets?", "An order that size goes to Mr. Ochoa. I already passed him your message.", "ti", "1.7"]]),
         feat=([("Medidas y precio", "Pones cada mueble con sus medidas, color y precio. Contesta con eso cuando preguntan si les cabe."), F_APARTA_ES,
                ("Entregas agendadas (Pro)", "Con el plan Pro agenda el día de entrega o la visita a la tienda y se lo recuerda a tu cliente."),
                ("Costo de entrega", "Contesta cuánto cuesta llevarlo y a dónde llegas, con tus datos."),
                ("Pedidos grandes, para ti", "Precios por volumen u ofertas: no promete nada, te lo pasa para que tú decidas.")],
               [("Measurements and price", "You list each piece with its measurements, color and price. It answers with that when they ask if it’ll fit."), F_APARTA_EN,
                ("Booked deliveries (Pro)", "On the Pro plan it books the delivery day or the store visit and reminds your customer."),
                ("Delivery cost", "Answers what delivery costs and where you go, with your details."),
                ("Big orders go to you", "Volume pricing or offers: it promises nothing and passes them to you to decide.")])),
    dict(es="salones", en="salons", giro="citas", tipo="cita",
         crumb=("Salones de belleza", "Hair salons"),
         title=("neuri.bots para salones — Bot de Instagram que agenda en tu salón de belleza", "neuri.bots for salons — Instagram bot that books for your hair salon"),
         desc=("Bot de Instagram, Messenger y WhatsApp para salones y estéticas: contesta precios de corte y color, ofrece horarios libres y agenda. Desde $49 USD/mes.",
               "Instagram, Messenger and WhatsApp bot for hair salons: answers cut and color prices, offers open times and books the appointment. From $49/month."),
         h1=("«¿Cuánto cuestan las mechas?» <em>Contestado y con cita.</em>", "“How much are highlights?” <em>Answered and booked.</em>"),
         lead=("Corte, tinte, mechas, peinados: neuri.bots contesta tus precios, ofrece tus horarios libres y agenda la cita con la duración de cada servicio. Tú sigues con la clienta en la silla.",
               "Cuts, color, highlights, styling: neuri.bots answers your prices, offers your open times and books the appointment with each service’s length. You stay with the client in the chair."),
         cta=("Quiero mi asistente para mi salón", "Get my salon assistant"),
         negocio=("Estética Marisol", "Cabello y color · hoy", "Marisol Salon", "Hair & color · today"), stats=(29, 8, 2),
         feed=([["ig", "Fernanda C.", "FC", "#F7B48C", "10:30 pm", "¿Cuánto cuestan las mechas?", "Las mechas van desde $120 y tardan unas 3 horas. ¿Te busco lugar?", "ok", "1.9"],
                ["ig", "Fernanda C.", "FC", "#F7B48C", "10:31 pm", "Sí, el viernes en la mañana", "El viernes tengo libre a las 9:00 o a las 10:30. ¿Cuál te queda?", "ok", "1.8"],
                ["ig", "Fernanda C.", "FC", "#F7B48C", "10:32 pm", "9:00 porfa", "Agendada: viernes 9:00, mechas. Te recuerdo un día antes.", "ci", "2.0"],
                ["ms", "Gaby R.", "GR", "#8FE0B4", "8:15 am", "¿Me igualas un color que me hicieron en otro lado?", "Eso lo tiene que ver Marisol. Le paso tu mensaje.", "ti", "1.6"]],
               [["ig", "Fernanda C.", "FC", "#F7B48C", "10:30 pm", "How much are highlights?", "Highlights start at $120 and take about 3 hours. Want me to find you a spot?", "ok", "1.9"],
                ["ig", "Fernanda C.", "FC", "#F7B48C", "10:31 pm", "Yes, Friday morning", "Friday I have 9:00 or 10:30 open. Which works for you?", "ok", "1.8"],
                ["ig", "Fernanda C.", "FC", "#F7B48C", "10:32 pm", "9:00 please", "Booked: Friday 9:00, highlights. I’ll remind you the day before.", "ci", "2.0"],
                ["ms", "Gaby R.", "GR", "#8FE0B4", "8:15 am", "Can you match a color I got somewhere else?", "Marisol needs to see that. I’ll pass her your message.", "ti", "1.6"]]),
         feat=([F_HORAS_ES, F_RECU_ES, F_CAMB_ES,
                ("Tus servicios y tu horario", "Pones cada servicio con su duración y precio, tu horario por día y tu descanso de mediodía."), F_ANTI_ES],
               [F_HORAS_EN, F_RECU_EN, F_CAMB_EN,
                ("Your services and hours", "You add each service with its length and price, your hours by day and your lunch break."), F_ANTI_EN])),
    dict(es="gimnasios", en="gyms", giro="citas", tipo="cita",
         crumb=("Gimnasios y estudios", "Gyms & studios"),
         title=("neuri.bots para gimnasios — Bot de Instagram para tu gimnasio o estudio", "neuri.bots for gyms — Instagram bot for your gym or studio"),
         desc=("Bot de Instagram, Messenger y WhatsApp para gimnasios y estudios: contesta mensualidad y horarios y agenda la clase de prueba. Desde $49 USD/mes.",
               "Instagram, Messenger and WhatsApp bot for gyms and studios: answers membership prices and class times and books the trial class. From $49/month."),
         h1=("«¿Cuánto es la mensualidad?» <em>Contestado y con clase de prueba.</em>", "“How much is the membership?” <em>Answered, trial class booked.</em>"),
         lead=("Gimnasio, box, yoga, baile: neuri.bots contesta tu mensualidad y tus horarios de clase, y agenda la clase de prueba en tu agenda. Tú sigues dando la clase.",
               "Gym, boxing, yoga, dance: neuri.bots answers your membership price and class times, and books the trial class on your calendar. You keep teaching."),
         cta=("Quiero mi asistente para mi gimnasio", "Get my gym assistant"),
         negocio=("Box Norte", "Gimnasio · hoy", "North Box Gym", "Gym · today"), stats=(41, 7, 2),
         feed=([["ig", "Óscar D.", "OD", "#8FE0B4", "9:20 pm", "¿Cuánto es la mensualidad?", "La mensualidad es de $45 e incluye todas las clases. ¿Quieres venir a una clase de prueba?", "ok", "1.8"],
                ["ig", "Óscar D.", "OD", "#8FE0B4", "9:21 pm", "Sí, mañana temprano", "Mañana tengo lugar a las 6:00 o a las 7:00 am. ¿Cuál te queda?", "ok", "1.7"],
                ["ig", "Óscar D.", "OD", "#8FE0B4", "9:22 pm", "6:00", "Agendada: mañana 6:00 am, clase de prueba. Te mando un recordatorio antes.", "ci", "2.0"],
                ["ms", "Paty L.", "PL", "#F2C14E", "7:45 am", "¿Me congelan la membresía un mes?", "Eso lo decide el coach Beto. Le paso tu mensaje.", "ti", "1.6"]],
               [["ig", "Oscar D.", "OD", "#8FE0B4", "9:20 pm", "How much is the membership?", "Membership is $45 a month and includes every class. Want to come to a trial class?", "ok", "1.8"],
                ["ig", "Oscar D.", "OD", "#8FE0B4", "9:21 pm", "Yes, early tomorrow", "Tomorrow I have spots at 6:00 or 7:00 am. Which works for you?", "ok", "1.7"],
                ["ig", "Oscar D.", "OD", "#8FE0B4", "9:22 pm", "6:00", "Booked: tomorrow 6:00 am, trial class. I’ll send you a reminder before.", "ci", "2.0"],
                ["ms", "Patty L.", "PL", "#F2C14E", "7:45 am", "Can you freeze my membership for a month?", "Coach Beto decides that. I’ll pass him your message.", "ti", "1.6"]]),
         feat=([("Mensualidad y horarios", "Pones tus planes, precios y horario de clases. Contesta con eso, a cualquier hora."),
                ("Clase de prueba agendada", "Ofrece los horarios libres de tu agenda y aparta la clase de prueba que elijan. No ofrece uno que ya esté lleno."),
                F_RECU_ES, F_CAMB_ES,
                ("Lo especial, para ti", "Congelar la membresía, precios por grupo o una lesión: no promete nada, te lo pasa.")],
               [("Membership and class times", "You add your plans, prices and class schedule. It answers with that, any time of day."),
                ("Trial class booked", "Offers the open times on your calendar and holds the trial class they pick. It doesn’t offer one that’s already full."),
                F_RECU_EN, F_CAMB_EN,
                ("Special cases go to you", "Freezing a membership, group pricing or an injury: it promises nothing and passes it to you.")])),
    dict(es="reposteria", en="bakeries", giro="comida", tipo="pedido",
         crumb=("Repostería y pasteles", "Bakeries & cakes"),
         title=("neuri.bots para repostería — Bot de Instagram que toma pedidos de pasteles", "neuri.bots for bakeries — Instagram bot that takes cake orders"),
         desc=("Bot de Instagram, Messenger y WhatsApp para reposterías: contesta precios, toma el pedido para el día que lo quieren y avisa cuando está listo. Desde $49 USD/mes.",
               "Instagram, Messenger and WhatsApp bot for bakeries: answers prices, takes the order for the day they want it and lets them know when it’s ready. From $49/month."),
         h1=("«¿Tienes pastel para el sábado?» <em>Pedido anotado.</em>", "“Can I get a cake for Saturday?” <em>Order logged.</em>"),
         lead=("Pasteles, galletas, postres: neuri.bots contesta tus precios, toma el pedido para el día que lo quieren, suma el total y te lo deja listo para hornear.",
               "Cakes, cookies, desserts: neuri.bots answers your prices, takes the order for the day they want it, adds up the total and hands it to you ready to bake."),
         cta=("Quiero mi asistente para mi repostería", "Get my bakery assistant"),
         negocio=("Dulce Abril", "Pasteles y postres · hoy", "Sweet Abril", "Cakes & desserts · today"), stats=(27, 9, 3),
         feed=([["ig", "Mónica F.", "MF", "#F7B48C", "8:40 pm", "¿Tienes pastel de tres leches para el sábado?", "Sí. El de tres leches para 20 personas cuesta $55. ¿Te lo anoto para el sábado?", "ok", "2.0"],
                ["ig", "Mónica F.", "MF", "#F7B48C", "8:41 pm", "Sí, lo recojo a las 2", "Anotado: tres leches para 20, sábado 2:00 pm. Total $55. Te aviso por aquí cuando esté listo.", "pe", "2.3"],
                ["ms", "Laura E.", "LE", "#8FE0B4", "9:10 am", "¿Hacen pastel de 3 pisos con diseño?", "Un pastel con diseño lo cotiza Abril directamente. Ya le pasé tu mensaje.", "ti", "1.7"],
                ["ig", "Beto N.", "BN", "#F2C14E", "9:30 am", "¿Tienen galletas por docena?", "Sí: la docena de galletas de mantequilla está en $14. ¿Te anoto una?", "ok", "1.6"]],
               [["ig", "Monica F.", "MF", "#F7B48C", "8:40 pm", "Do you have a tres leches cake for Saturday?", "Yes. The tres leches for 20 people is $55. Want me to put you down for Saturday?", "ok", "2.0"],
                ["ig", "Monica F.", "MF", "#F7B48C", "8:41 pm", "Yes, I’ll pick it up at 2", "Got it: tres leches for 20, Saturday 2:00 pm. Total $55. I’ll message you here when it’s ready.", "pe", "2.3"],
                ["ms", "Laura E.", "LE", "#8FE0B4", "9:10 am", "Do you make 3-tier custom cakes?", "Custom cakes are quoted by Abril herself. I already passed her your message.", "ti", "1.7"],
                ["ig", "Bob N.", "BN", "#F2C14E", "9:30 am", "Do you sell cookies by the dozen?", "Yes: a dozen butter cookies is $14. Want me to add one?", "ok", "1.6"]]),
         feat=([("Tus postres y precios", "Subes tus pasteles, tamaños y precios. Contesta qué hay, cuánto cuesta y para cuántos alcanza."),
                ("El pedido para su día", "Pregunta para qué día y a qué hora pasan, suma el total y lo deja en «Pedidos de hoy»."),
                ("Aviso «listo» y pago", "Marcas Listo y le llega «tu pedido está listo» por DM. Si quieres, comparte tu propio link de pago."),
                ("Diseños, para ti", "Un pastel con diseño o un pedido grande no lo cotiza solo: te lo pasa."),
                ("Sin saturarte", "Cuando ya no alcanzas, avisa con amabilidad en lugar de aceptar más.")],
               [("Your desserts and prices", "Upload your cakes, sizes and prices. It answers what you have, what it costs and how many it serves."),
                ("The order for their day", "Asks what day and time they’ll come by, adds up the total and drops it in “Today’s orders”."),
                ("“Ready” alert and payment", "Tap Ready and they get “your order is ready” by DM. If you want, share your own payment link."),
                ("Custom designs go to you", "A custom-design cake or a big order isn’t quoted on its own: it passes it to you."),
                ("No overload", "When you’re at capacity, it lets people know kindly instead of taking more.")])),
    dict(es="joyeria", en="jewelry", giro="ropa", tipo="venta",
         crumb=("Joyerías", "Jewelry stores"),
         title=("neuri.bots para joyerías — Bot de Instagram para tu joyería", "neuri.bots for jewelry stores — Instagram bot for your jewelry shop"),
         desc=("Bot de Instagram, Messenger y WhatsApp para joyerías: contesta precios, material y medidas con tu hoja de productos y aparta la pieza. Desde $49 USD/mes.",
               "Instagram, Messenger and WhatsApp bot for jewelry stores: answers prices, materials and sizes from your product sheet and holds the piece. From $49/month."),
         h1=("«¿Es de plata?» <em>Contestado con tus datos.</em>", "“Is it sterling silver?” <em>Answered with your details.</em>"),
         lead=("Anillos, cadenas, aretes: neuri.bots contesta precio, material y medida con tu hoja de productos, y aparta la pieza para quien la pide. Lo que necesita tu decisión te llega a ti.",
               "Rings, chains, earrings: neuri.bots answers price, material and size from your product sheet, and holds the piece for whoever asks. Anything that needs your call comes to you."),
         cta=("Quiero mi asistente para mi joyería", "Get my jewelry store assistant"),
         negocio=("Joyería Brillo", "Plata y oro · hoy", "Brillo Jewelry", "Silver & gold · today"), stats=(31, 4, 2),
         feed=([["ig", "Claudia H.", "CH", "#F2C14E", "10:50 pm", "¿El anillo de corazón es de plata?", "Sí, es de plata .925. Cuesta $42 y lo tenemos en medida 6 y 7. ¿Te lo aparto?", "ok", "1.9"],
                ["ig", "Claudia H.", "CH", "#F2C14E", "10:51 pm", "En 7, porfa", "Listo, el anillo en medida 7 quedó apartado a tu nombre hasta mañana a las 6 pm.", "ap", "2.1"],
                ["ms", "Iván R.", "IR", "#8FE0B4", "9:00 am", "¿Me graban un nombre en la cadena?", "El grabado lo ve Sofi directamente. Ya le pasé tu mensaje.", "ti", "1.6"],
                ["ig", "Nora P.", "NP", "#C5D2CB", "9:20 am", "¿Hacen envíos?", "Sí. El envío sale en $8 y llega en 3 días hábiles.", "ok", "1.7"]],
               [["ig", "Claudia H.", "CH", "#F2C14E", "10:50 pm", "Is the heart ring sterling silver?", "Yes, it’s .925 sterling silver. It’s $42 and we have sizes 6 and 7. Want me to hold it?", "ok", "1.9"],
                ["ig", "Claudia H.", "CH", "#F2C14E", "10:51 pm", "Size 7, please", "Done, the ring in size 7 is on hold under your name until 6 pm tomorrow.", "ap", "2.1"],
                ["ms", "Ivan R.", "IR", "#8FE0B4", "9:00 am", "Can you engrave a name on the chain?", "Sofi handles engraving herself. I already passed her your message.", "ti", "1.6"],
                ["ig", "Nora P.", "NP", "#C5D2CB", "9:20 am", "Do you ship?", "Yes. Shipping is $8 and takes 3 business days.", "ok", "1.7"]]),
         feat=([("Precio, material y medida", "Pones cada pieza con su material, medidas y precio. Contesta con eso, sin inventar."), F_APARTA_ES, F_ENVIO_ES,
                ("Lo especial, para ti", "Grabados, piezas sobre pedido o descuentos: no promete nada, te lo pasa."), F_ETIQ_ES],
               [("Price, material and size", "You list each piece with its material, size and price. It answers with that, no guessing."), F_APARTA_EN, F_ENVIO_EN,
                ("Special requests go to you", "Engraving, custom pieces or discounts: it promises nothing and passes them to you."), F_ETIQ_EN])),
    dict(es="mascotas", en="pets", giro="citas", tipo="cita",
         crumb=("Estéticas de mascotas", "Pet grooming"),
         title=("neuri.bots para mascotas — Bot de Instagram que agenda baños y cortes", "neuri.bots for pet groomers — Instagram bot that books baths and cuts"),
         desc=("Bot de Instagram, Messenger y WhatsApp para estéticas de mascotas: contesta precios por tamaño, ofrece horarios libres y agenda el baño o corte. Desde $49 USD/mes.",
               "Instagram, Messenger and WhatsApp bot for pet groomers: answers prices by size, offers open times and books the bath or cut. From $49/month."),
         h1=("«¿Cuánto cuesta bañar a mi perro?» <em>Contestado y agendado.</em>", "“How much to bathe my dog?” <em>Answered and booked.</em>"),
         lead=("Baño, corte, uñas: neuri.bots contesta tus precios según el tamaño, ofrece tus horarios libres y agenda la cita. Tú sigues con el perrito en la mesa.",
               "Baths, cuts, nails: neuri.bots answers your prices by size, offers your open times and books the appointment. You stay with the pup on the table."),
         cta=("Quiero mi asistente para mi estética", "Get my grooming assistant"),
         negocio=("Patitas Spa", "Estética canina · hoy", "Patitas Spa", "Dog grooming · today"), stats=(22, 7, 1),
         feed=([["ig", "Rebeca A.", "RA", "#8FE0B4", "9:35 pm", "¿Cuánto cuesta bañar a un schnauzer?", "Baño y corte para perro mediano: $45. El sábado tengo libre a las 9:00 y a las 11:30. ¿Cuál te queda?", "ok", "2.0"],
                ["ig", "Rebeca A.", "RA", "#8FE0B4", "9:36 pm", "11:30", "Agendada: sábado 11:30, baño y corte. Te recuerdo un día antes.", "ci", "1.9"],
                ["ms", "Tomás G.", "TG", "#F2C14E", "8:10 am", "Mi perro es muy nervioso, ¿lo pueden atender?", "Eso lo ve Lety directamente. Le paso tu mensaje.", "ti", "1.6"],
                ["ig", "Elena V.", "EV", "#F7B48C", "8:25 am", "¿Tienen lugar hoy?", "Hoy tengo libre a las 4:00 pm. ¿Te lo aparto?", "ok", "1.7"]],
               [["ig", "Rebecca A.", "RA", "#8FE0B4", "9:35 pm", "How much to bathe a schnauzer?", "Bath and cut for a medium dog: $45. Saturday I have 9:00 and 11:30 open. Which works for you?", "ok", "2.0"],
                ["ig", "Rebecca A.", "RA", "#8FE0B4", "9:36 pm", "11:30", "Booked: Saturday 11:30, bath and cut. I’ll remind you the day before.", "ci", "1.9"],
                ["ms", "Tom G.", "TG", "#F2C14E", "8:10 am", "My dog gets really nervous, can you take him?", "Lety handles that herself. I’ll pass her your message.", "ti", "1.6"],
                ["ig", "Elena V.", "EV", "#F7B48C", "8:25 am", "Any openings today?", "Today I have 4:00 pm open. Want me to hold it?", "ok", "1.7"]]),
         feat=([F_HORAS_ES, F_RECU_ES, F_CAMB_ES,
                ("Tus servicios y precios", "Pones cada servicio con su duración y su precio, por ejemplo por tamaño, y tu horario por día."), F_ANTI_ES],
               [F_HORAS_EN, F_RECU_EN, F_CAMB_EN,
                ("Your services and prices", "You add each service with its length and price, for example by size, plus your hours by day."), F_ANTI_EN])),
]

ES_BASE, EN_BASE = "/sigue-disponible/", "/en/still-available/"
OTROS_ES = '<a href="/sigue-disponible/citas/">Citas</a><a href="/sigue-disponible/comida/">Comida y café</a><a href="/sigue-disponible/creadores/">Creadores</a><a href="/sigue-disponible/">Vendedores de Marketplace</a>'
OTROS_EN = '<a href="/en/still-available/appointments/">Appointments</a><a href="/en/still-available/food/">Food & coffee</a><a href="/en/still-available/creators/">Creators</a><a href="/en/still-available/">Marketplace sellers</a>'


def sub1(pat, rep, s, flags=0):
    out, n = re.subn(pat, rep if callable(rep) else (lambda m: rep), s, count=1, flags=flags)
    assert n == 1, f"no encontré: {pat[:70]}"
    return out


def feat_html(items):
    a = "".join(f'<div class="reveal"><h3>{html.escape(t, quote=False)}</h3><p>{html.escape(p, quote=False)}</p></div>' for t, p in items[:3])
    b = "".join(f'<div class="reveal"><h3>{html.escape(t, quote=False)}</h3><p>{html.escape(p, quote=False)}</p></div>' for t, p in items[3:])
    return f'<div class="feat">{a}</div>\n  <div class="feat" style="grid-template-columns:repeat(2,minmax(0,1fr))">{b}</div>'


def faq_html(items, en):
    t = ("Before you sign up.", "Read the terms", "/en/still-available/terms/") if en else ("Antes de darte de alta.", "Leer los términos", "/sigue-disponible/terminos/")
    det = "\n".join(f"    <details><summary>{html.escape(q, quote=False)}</summary><p>{html.escape(a, quote=False)}</p></details>" for q, a in items)
    return (f'<section class="wrap band" id="dudas" aria-labelledby="dudas-t"><div class="faq">\n'
            f'  <div class="stack" style="gap:16px"><h2 class="h2" id="dudas-t">{t[0]}</h2><p><a href="{t[2]}" style="display:inline-block;min-height:24px;line-height:24px">{t[1]}</a></p></div>\n'
            f'  <div>\n{det}\n  </div>\n</div></section>\n')


def faq_ld(items):
    return json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}, ensure_ascii=False)


def pagina(g, en):
    i = 1 if en else 0
    base = EN_BASE if en else ES_BASE
    tpl = (ROOT / ("en/still-available/food/index.html" if en else "sigue-disponible/comida/index.html")).read_text()
    slug_own, slug_par = (g["en"], g["es"]) if en else (g["es"], g["en"])
    own = f"https://neuri.tech{base}{slug_own}/"
    es_url, en_url = f"https://neuri.tech{ES_BASE}{g['es']}/", f"https://neuri.tech{EN_BASE}{g['en']}/"
    s = tpl
    s = s.replace("https://neuri.tech/en/still-available/food/", "@@EN@@").replace("https://neuri.tech/sigue-disponible/comida/", "@@ES@@")
    s = s.replace("@@EN@@", en_url).replace("@@ES@@", es_url)
    old_title = re.search(r"<title>(.*?)</title>", s).group(1)
    old_desc = re.search(r'name="description" content="([^"]*)"', s).group(1)
    s = s.replace(old_title, html.escape(g["title"][i], quote=False)).replace(old_desc, html.escape(g["desc"][i], quote=False))
    s = s.replace(f'<meta name="description" content="{html.escape(g["desc"][i], quote=False)}">',
                  f'<meta name="description" content="{html.escape(g["desc"][i], quote=False)}">\n{ROBOTS}', 1)
    # Selector de idioma al par.
    par_path = f"{ES_BASE}{g['es']}/" if en else f"{EN_BASE}{g['en']}/"
    s = sub1(r'href="/(?:sigue-disponible/comida|en/still-available/food)/" (lang="(?:es|en)" hreflang)', lambda m: f'href="{par_path}" ' + m.group(1), s)
    s = s.replace("?giro=comida", f"?giro={g['giro']}")
    s = sub1(r'(<nav class="crumbs"[^>]*>.*?<span>/</span><span>)[^<]*(</span>)', lambda_safe(g["crumb"][i]), s)
    s = sub1(r'<h1 class="rise">.*?</h1>', f'<h1 class="rise">{g["h1"][i]}</h1>', s)
    s = re.sub(r'(<p class="lead rise rise-2">).*?(</p>)', lambda m: m.group(1) + html.escape(g["lead"][i], quote=False) + m.group(2), s, count=1)
    s = sub1(r"(Get my food assistant|Quiero mi asistente de comida)", g["cta"][i], s)
    s = sub1(r'data-feed="comida"', f'data-feed="{slug_es(g)}"', s)
    n = g["negocio"]
    nombre = (f"{n[2]} assistant<small>{n[3]}</small>" if en else f"Asistente de {n[0]}<small>{n[1]}</small>")
    s = re.sub(
        r'(<div class="cons-id"><span class="core" aria-hidden="true"></span><span>).*?(</span></div>)', lambda m: m.group(1) + html.escape(nombre, quote=False).replace("&lt;small&gt;", "<small>").replace("&lt;/small&gt;", "</small>") + m.group(2), s, count=1)
    st = g["stats"]
    lab = ("Answered today", STAT[g["tipo"]][1], "For you") if en else ("Contestadas hoy", STAT[g["tipo"]][0], "Para ti")
    s = re.sub(r'<div class="cons-stats">.*?</div></div>', lambda m: f'<div class="cons-stats"><div><b data-stat>{st[0]}</b><span>{lab[0]}</span></div><div><b data-stat>{st[1]}</b><span>{lab[1]}</span></div><div><b data-stat>{st[2]}</b><span>{lab[2]}</span></div></div>', s, count=1)
    s = sub1(r"<span>Instagram · Messenger</span></div>", "<span>Instagram · Messenger · WhatsApp</span></div>", s)
    s = re.sub(r'<div class="feat">.*?</div></div>\n  <div class="feat" style="grid-template-columns:repeat\(2,minmax\(0,1fr\)\)">.*?</div></div>', lambda m: feat_html(g["feat"][i]), s, count=1, flags=re.S)
    saber = SABER[g["tipo"]][i]
    s = re.sub(r'<div class="saber reveal">.*?</div></div>', lambda m: '<div class="saber reveal">' + "".join(f"<div><p>{html.escape(x, quote=False)}</p></div>" for x in saber) + "</div>", s, count=1)
    faq = FAQ[g["tipo"]][i]
    s = sub1(r'\n<section class="wrap band"><div class="stack" style="gap:20px">', "\n" + faq_html(faq, en) + '\n<section class="wrap band"><div class="stack" style="gap:20px">', s)
    s = re.sub(r'<div class="otros">.*?</div>', lambda m: f'<div class="otros">{OTROS_EN if en else OTROS_ES}</div>', s, count=1)
    # JSON-LD: WebPage al día + FAQPage igual a las preguntas visibles.
    s = s.replace('"dateModified": "2026-11-23"', f'"dateModified": "{FECHA}"')
    s = re.sub(r'(<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "WebPage".*?</script>)',
               lambda m: m.group(1) + f'\n<script type="application/ld+json">{faq_ld(faq)}</script>', s, count=1)
    s = re.sub(r'<time datetime="2026-11-23">[^<]*</time>', f'<time datetime="{FECHA}">{FECHA_EN if en else FECHA_ES}</time>', s)
    s = sub1(r"/assets/bots-v3\.js\?v=[^\"]+", f"/assets/bots-v3.js?v={JS_VER}", s)
    for viejo in ("comida", "food", "Sushi"):
        assert viejo not in re.sub(r'href="[^"]*"', "", s.split("<main", 1)[1].split("</main>")[0]).replace("Comida y café", "").replace("Food & coffee", ""), f"{slug_own}: queda «{viejo}» de la plantilla"
    out = ROOT / base.strip("/") / slug_own / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(s)
    return out


def lambda_safe(txt):
    return lambda m: m.group(1) + html.escape(txt, quote=False) + m.group(2)


def slug_es(g):
    return "giro-" + g["es"]


def js_feeds():
    """Escribe los ejemplos de cada giro en FEEDS de assets/bots-v3.js (bloque marcado, idempotente)."""
    p = ROOT / "assets/bots-v3.js"
    s = p.read_text()
    s = re.sub(r"\n  // seo-bots-giros-1222 >>>.*?// <<< seo-bots-giros-1222\n", "\n", s, flags=re.S)
    def bloque(i):
        filas = ",\n".join(f"    {json.dumps(slug_es(g))}:{json.dumps(g['feed'][i], ensure_ascii=False)}" for g in GIROS)
        return filas
    add = ("\n  // seo-bots-giros-1222 >>> ejemplos de las páginas por giro en vista previa (scripts/seo-bots-giros.py)\n"
           "  (function(){ var X = NEURI_EN ? {\n" + bloque(1) + "\n  } : {\n" + bloque(0) + "\n  }; for (var k in X) FEEDS[k] = X[k]; })();\n"
           "  // <<< seo-bots-giros-1222\n")
    ancla = "  function thread(m){"
    assert s.count(ancla) == 1
    s = s.replace(ancla, add.lstrip("\n") + ancla, 1)
    p.write_text(s)


if __name__ == "__main__":
    js_feeds()
    for g in GIROS:
        for en in (False, True):
            print(pagina(g, en).relative_to(ROOT))
