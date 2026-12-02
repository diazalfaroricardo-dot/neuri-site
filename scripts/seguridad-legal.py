#!/usr/bin/env python3
"""Genera las políticas de seguridad de Neuri LLC (requisito de la revisión DSPR/USDS de TikTok).

  /en/legal/security/   EN  — Information Security, Access Control e Incident Response
  /legal/seguridad/     ES  — misma página en español
  /legal/security/      redirección a /en/legal/security/ (la URL que citan los cuestionarios)

Toma el encabezado y el pie de /legal/meta/ y /en/legal/meta/ (chrome de marca ya en línea).
Mientras FIRMADA sea None, las páginas llevan noindex y el aviso «pendiente de firma»
y quedan fuera del sitemap y del índice /legal/. Al firmar: poner FIRMADA = "YYYY-MM-DD",
correr el script, sumar las URLs al sitemap y al índice legal.
Después de correrlo: python3 scripts/csp-meta.py (pone la CSP también en la redirección).
"""
import json
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FIRMADA = "2026-12-01"  # Ricardo firmó en el chat el 1-dic-2026 18:58 Phoenix
ACTUALIZADA = "2026-12-01"

EN = {
    "plantilla": "en/legal/meta/index.html",
    "salida": "en/legal/security/index.html",
    "url": "https://neuri.tech/en/legal/security/",
    "lang": "en",
    "titulo": "Security policies | Neuri",
    "desc": "Neuri LLC's Information Security, Access Control and Incident Response policies.",
    "otro": "/legal/seguridad/",
    "viejo_otro": "/legal/meta/",
}
ES = {
    "plantilla": "legal/meta/index.html",
    "salida": "legal/seguridad/index.html",
    "url": "https://neuri.tech/legal/seguridad/",
    "lang": "es",
    "titulo": "Políticas de seguridad | Neuri",
    "desc": "Políticas de seguridad de la información, control de acceso y respuesta a incidentes de Neuri LLC.",
    "otro": "/en/legal/security/",
    "viejo_otro": "/en/legal/meta/",
}


def firma_en():
    if FIRMADA:
        return (f'<p><b>Approved and signed by:</b> Ricardo Diaz Alfaro, Owner and sole member, Neuri LLC.<br>'
                f'<b>Signed:</b> {FIRMADA} · <b>Effective:</b> {FIRMADA} · <b>Next review:</b> no later than one year after signing.</p>')
    return ('<div class="borrador"><strong>Pending owner signature</strong>Draft prepared for approval. '
            'Effective on the date the owner signs it.</div>')


def firma_es():
    if FIRMADA:
        return (f'<p><b>Aprobada y firmada por:</b> Ricardo Diaz Alfaro, dueño y único miembro de Neuri LLC.<br>'
                f'<b>Firma:</b> {FIRMADA} · <b>Vigente desde:</b> {FIRMADA} · <b>Próxima revisión:</b> a más tardar un año después de la firma.</p>')
    return ('<div class="borrador"><strong>Pendiente de firma del dueño</strong>Borrador para aprobación. '
            'Entra en vigor el día que el dueño la firme.</div>')


def cuerpo_en():
    return f"""<div class="code">NEURI LLC · LEGAL · SECURITY</div>
<h1>Security policies</h1>
<p class="lead">How Neuri LLC protects its systems and the data it receives from customers and from platform APIs (TikTok, Meta and Google). Owner: Ricardo Diaz Alfaro. Reviewed at least once a year and after any incident. Last updated: December 1, 2026.</p>
{firma_en()}
<nav class="indice" aria-label="On this page"><ol>
<li><a href="#infosec">Information Security Policy</a></li>
<li><a href="#access">Access Control Policy</a></li>
<li><a href="#incident">Incident Response Policy</a></li>
<li><a href="#contact">Contact</a></li>
</ol></nav>
<section aria-labelledby="infosec">
<h2 id="infosec">1. Information Security Policy</h2>
<ul>
<li><b>Scope:</b> all Neuri systems, code, accounts and data, including data received from the TikTok, Meta and Google APIs.</li>
<li><b>Accountability:</b> the owner is responsible for security and privacy, approves this policy and reviews it at least once a year or after any incident.</li>
<li><b>Secure by default:</b> every new feature gets a short threat model, deny-by-default access checks, server-side input validation, output escaping, rate limits on public or costly routes, no secrets in front-end code or logs, and at least one automated attack test before release.</li>
<li><b>Encryption:</b> TLS 1.2 or higher in transit, with HSTS; AES-256 at rest through our hosting providers; application-level AES-256-GCM for third-party access tokens; one-way hashes for end-user IDs in logs.</li>
<li><b>Data handling:</b> collect only what a feature needs; process and store personal data in the United States; delete it on the schedules in each product's privacy notice; never sell it or use it to train AI models.</li>
<li><b>Workstation baseline:</b> full-disk encryption, OS firewall, built-in anti-malware, automatic security updates, screen lock after at most 15 minutes of inactivity, and MFA on every administrator account.</li>
<li><b>Vendors:</b> use only subprocessors with published security controls (for example SOC 2 reports); review them yearly and before adding a new one.</li>
<li><b>Monitoring:</b> daily automated security audit, scheduled vulnerability scans, dependency audits, secret scanning on every code push, and error and uptime alerts. Findings are tracked until fixed.</li>
</ul>
</section>
<section aria-labelledby="access">
<h2 id="access">2. Access Control Policy</h2>
<ul>
<li><b>Need-to-know and least privilege:</b> access is granted only to the person and to the extent a task requires. Today the only person with production access is the owner.</li>
<li><b>Authentication:</b> MFA is required on every account with administrator rights (cloud hosting, database, code repository, email, payments, AI provider and platform developer accounts). Passwords are unique and kept in a password manager.</li>
<li><b>Service credentials:</b> API keys and tokens live only in the hosting provider's encrypted variables, are never committed to code (enforced by secret scanning), and are rotated when exposure is suspected or when a person with access leaves.</li>
<li><b>Customer accounts:</b> each business sees only its own data. Every request checks ownership, and automated tests try cross-account access.</li>
<li><b>Logging:</b> sensitive actions (sign-in, data export, deletion, permission and plan changes) go to an audit log kept for 12 months, without message content.</li>
<li><b>Review:</b> the owner reviews all accounts, keys and access at least once a year and removes anything unused. If anyone else is ever given access, it is role-based and removed the same day the need ends.</li>
</ul>
</section>
<section aria-labelledby="incident">
<h2 id="incident">3. Incident Response Policy</h2>
<ul>
<li><b>What counts:</b> any suspected unauthorized access to, loss of or disclosure of personal data or credentials, or an outage of a production service.</li>
<li><b>Detect:</b> uptime monitors, error alerts, the daily security audit and reports sent to <a href="mailto:hola@neuri.tech">hola@neuri.tech</a>.</li>
<li><b>Contain within hours:</b> revoke or rotate affected keys and tokens, disconnect affected integrations, and pause affected features with their feature flags.</li>
<li><b>Assess:</b> what data, which users, which platforms, and how it happened. Keep a written timeline.</li>
<li><b>Notify:</b> affected platforms (TikTok, Meta, Google) as their terms require, and affected people without undue delay, within Arizona's 45-day legal limit (A.R.S. § 18-552) and any stricter applicable law.</li>
<li><b>Recover and learn:</b> restore from encrypted backups if needed, fix the root cause, add a test that would have caught it, and file a written incident report.</li>
<li><b>Practice:</b> a restore or incident drill at least once a year, with its result recorded.</li>
</ul>
</section>
<section aria-labelledby="contact">
<h2 id="contact">4. Contact</h2>
<p>Security and privacy questions or reports: <a href="mailto:hola@neuri.tech">hola@neuri.tech</a>. Neuri LLC, 5818 W Raymond St, Phoenix, AZ 85043, USA.</p>
</section>
<p class="en" lang="es"><a href="/legal/seguridad/" hreflang="es">Leer esta página en español <span aria-hidden="true">→</span></a></p>
"""


def cuerpo_es():
    return f"""<div class="code">NEURI LLC · LEGAL · SEGURIDAD</div>
<h1>Políticas de seguridad</h1>
<p class="lead">Cómo protege Neuri LLC sus sistemas y los datos que recibe de sus clientes y de las APIs de plataformas (TikTok, Meta y Google). Responsable: Ricardo Diaz Alfaro. Se revisan al menos una vez al año y después de cualquier incidente. Última actualización: 1 de diciembre de 2026.</p>
{firma_es()}
<nav class="indice" aria-label="En esta página"><ol>
<li><a href="#infosec">Seguridad de la información</a></li>
<li><a href="#access">Control de acceso</a></li>
<li><a href="#incident">Respuesta a incidentes</a></li>
<li><a href="#contact">Contacto</a></li>
</ol></nav>
<section aria-labelledby="infosec">
<h2 id="infosec">1. Política de seguridad de la información</h2>
<ul>
<li><b>Alcance:</b> todos los sistemas, código, cuentas y datos de Neuri, incluidos los que recibimos de las APIs de TikTok, Meta y Google.</li>
<li><b>Responsable:</b> el dueño responde por la seguridad y la privacidad, aprueba esta política y la revisa al menos una vez al año o después de cualquier incidente.</li>
<li><b>Seguro por omisión:</b> cada función nueva lleva un modelo de amenazas corto, permisos negados por omisión, validación de datos en el servidor, salida escapada, límites de uso en rutas públicas o costosas, ningún secreto en el código del navegador ni en los registros, y al menos una prueba automática de ataque antes de salir.</li>
<li><b>Cifrado:</b> TLS 1.2 o superior en tránsito, con HSTS; AES-256 en reposo con nuestros proveedores de hosting; AES-256-GCM en la app para los tokens de terceros; hash de una vía para los identificadores de usuarios finales en los registros.</li>
<li><b>Manejo de datos:</b> recabar solo lo que una función necesita; procesar y guardar datos personales en Estados Unidos; borrarlos en los plazos del aviso de privacidad de cada producto; nunca venderlos ni usarlos para entrenar modelos de IA.</li>
<li><b>Equipo de trabajo:</b> disco cifrado, firewall del sistema, antimalware integrado, actualizaciones de seguridad automáticas, bloqueo de pantalla tras 15 minutos de inactividad como máximo, y verificación en dos pasos en toda cuenta de administrador.</li>
<li><b>Proveedores:</b> solo proveedores con controles de seguridad publicados (por ejemplo, reportes SOC 2); se revisan cada año y antes de sumar uno nuevo.</li>
<li><b>Monitoreo:</b> auditoría de seguridad automática diaria, escaneos de vulnerabilidades programados, auditoría de dependencias, búsqueda de secretos en cada cambio de código y alertas de errores y de caídas. Cada hallazgo se sigue hasta corregirlo.</li>
</ul>
</section>
<section aria-labelledby="access">
<h2 id="access">2. Política de control de acceso</h2>
<ul>
<li><b>Lo necesario y el mínimo privilegio:</b> el acceso se da solo a la persona y en la medida que una tarea lo requiere. Hoy la única persona con acceso a producción es el dueño.</li>
<li><b>Autenticación:</b> verificación en dos pasos obligatoria en toda cuenta con derechos de administrador (hosting, base de datos, repositorio de código, correo, pagos, proveedor de IA y cuentas de desarrollador de plataformas). Contraseñas únicas, guardadas en un administrador de contraseñas.</li>
<li><b>Credenciales de servicio:</b> las llaves y tokens viven solo en las variables cifradas del proveedor de hosting, nunca se suben al código (lo vigila la búsqueda de secretos) y se rotan si se sospecha que se expusieron o cuando sale una persona con acceso.</li>
<li><b>Cuentas de clientes:</b> cada negocio ve solo sus datos. Cada solicitud revisa a quién pertenece el dato, y hay pruebas automáticas que intentan entrar a otra cuenta.</li>
<li><b>Registro:</b> las acciones sensibles (inicio de sesión, exportar o borrar datos, cambios de permisos o de plan) quedan en una bitácora que se guarda 12 meses, sin el contenido de los mensajes.</li>
<li><b>Revisión:</b> el dueño revisa todas las cuentas, llaves y accesos al menos una vez al año y quita lo que no se usa. Si algún día alguien más tiene acceso, será por rol y se retira el mismo día que deje de necesitarlo.</li>
</ul>
</section>
<section aria-labelledby="incident">
<h2 id="incident">3. Política de respuesta a incidentes</h2>
<ul>
<li><b>Qué cuenta:</b> cualquier sospecha de acceso no autorizado, pérdida o divulgación de datos personales o de credenciales, o una caída de un servicio en producción.</li>
<li><b>Detectar:</b> monitores de disponibilidad, alertas de errores, la auditoría de seguridad diaria y los reportes que llegan a <a href="mailto:hola@neuri.tech">hola@neuri.tech</a>.</li>
<li><b>Contener en horas:</b> revocar o rotar llaves y tokens afectados, desconectar las integraciones afectadas y pausar las funciones afectadas con sus banderas.</li>
<li><b>Evaluar:</b> qué datos, qué usuarios, qué plataformas y cómo pasó. Llevar una cronología por escrito.</li>
<li><b>Avisar:</b> a las plataformas afectadas (TikTok, Meta, Google) como lo piden sus términos, y a las personas afectadas sin demora indebida, dentro del límite legal de 45 días de Arizona (A.R.S. § 18-552) y de cualquier ley aplicable más estricta.</li>
<li><b>Recuperar y aprender:</b> restaurar desde respaldos cifrados si hace falta, corregir la causa, agregar una prueba que lo habría detectado y escribir un reporte del incidente.</li>
<li><b>Practicar:</b> un simulacro de restauración o de incidente al menos una vez al año, con su resultado registrado.</li>
</ul>
</section>
<section aria-labelledby="contact">
<h2 id="contact">4. Contacto</h2>
<p>Dudas o reportes de seguridad y privacidad: <a href="mailto:hola@neuri.tech">hola@neuri.tech</a>. Neuri LLC, 5818 W Raymond St, Phoenix, AZ 85043, EE. UU.</p>
</section>
<p class="en" lang="en"><a href="/en/legal/security/" hreflang="en">Read this page in English <span aria-hidden="true">→</span></a></p>
"""


def armar(cfg, cuerpo):
    t = (RAIZ / cfg["plantilla"]).read_text(encoding="utf-8")
    ini = t.index("<!--contenido-->") + len("<!--contenido-->")
    fin = t.index("<!--/contenido-->")
    t = t[:ini] + "\n" + cuerpo + t[fin:]
    t = re.sub(r'<link rel="canonical" href="[^"]+">', f'<link rel="canonical" href="{cfg["url"]}">', t)
    t = re.sub(r'<link rel="alternate" hreflang="en-US" href="[^"]+">',
               '<link rel="alternate" hreflang="en-US" href="https://neuri.tech/en/legal/security/">', t)
    t = re.sub(r'<link rel="alternate" hreflang="es-US" href="[^"]+">',
               '<link rel="alternate" hreflang="es-US" href="https://neuri.tech/legal/seguridad/">', t)
    t = re.sub(r'<link rel="alternate" hreflang="x-default" href="[^"]+">',
               '<link rel="alternate" hreflang="x-default" href="https://neuri.tech/en/legal/security/">', t)
    t = re.sub(r"<title>[^<]+</title>", f"<title>{cfg['titulo']}</title>", t)
    t = re.sub(r'<meta name="description" content="[^"]+">', f'<meta name="description" content="{cfg["desc"]}">', t)
    # cambio de idioma en el encabezado y el pie
    t = t.replace(f'href="{cfg["viejo_otro"]}"', f'href="{cfg["otro"]}"')
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": cfg["titulo"], "description": cfg["desc"],
          "url": cfg["url"], "inLanguage": cfg["lang"],
          "isPartOf": {"@type": "WebSite", "name": "Neuri", "url": "https://neuri.tech/"},
          "publisher": {"@type": "Organization", "name": "Neuri LLC", "url": "https://neuri.tech/"}}
    t = re.sub(r'<script type="application/ld\+json">.*?</script>',
               '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>", t, flags=re.S)
    t = t.replace('<meta name="robots" content="noindex">', "")
    if not FIRMADA:
        t = t.replace("<title>", '<meta name="robots" content="noindex">\n<title>', 1)
    salida = RAIZ / cfg["salida"]
    salida.parent.mkdir(parents=True, exist_ok=True)
    salida.write_text(t, encoding="utf-8")
    print("escrito", cfg["salida"])


REDIRECCION = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="color-scheme" content="dark">
<meta name="robots" content="noindex">
<title>Security policies | Neuri</title>
<link rel="canonical" href="https://neuri.tech/en/legal/security/">
<meta http-equiv="refresh" content="0; url=/en/legal/security/">
</head><body><p><a href="/en/legal/security/">Neuri LLC security policies</a></p></body></html>
"""

if __name__ == "__main__":
    armar(EN, cuerpo_en())
    armar(ES, cuerpo_es())
    r = RAIZ / "legal/security/index.html"
    r.parent.mkdir(parents=True, exist_ok=True)
    r.write_text(REDIRECCION, encoding="utf-8")
    print("escrito legal/security/index.html (redirección)")
