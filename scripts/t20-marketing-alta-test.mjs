// t20 (reabierto por Ricardo 4-nov) → lanzamiento-1212: el alta de neuri.marketing ABRE. La landing (ES/EN),
// las portadas y llms.txt llevan a /empezar, dicen que crear la cuenta no pide tarjeta y no prometen
// «pronto» ni lista de espera. t23: mientras Neuri no esté registrado ante el SAT tampoco decimos
// «IVA incluido» / «VAT included». Uso: node scripts/t20-marketing-alta-test.mjs
import { readFileSync } from "node:fs";

const read = (f) => readFileSync(new URL(`../${f}`, import.meta.url), "utf8");
const fails = [];
const no = (f, re, why) => re.test(read(f)) && fails.push(`${f}: ${why} (${re})`);
const yes = (f, re, why) => re.test(read(f)) || fails.push(`${f}: falta ${why} (${re})`);

for (const [f, lang] of [
  ["marketing/index.html", "es"],
  ["en/marketing/index.html", "en"],
]) {
  no(f, /IVA incluido|VAT included|with VAT|IVA incl/i, "promete IVA incluido sin registro SAT");
  no(f, /<b>(Pronto|Soon)<\/b>|Lista de espera abierta|Waitlist open|Join the waitlist|Unirme a la lista/, "estado Pronto/lista de espera");
  no(f, /marketing\.neuri\.tech\/lista|data-form="marketing"|id="join"/, "formulario que promete avisar y no guarda (AUD29)");
  no(f, /Todavía no abrimos cuentas nuevas|we are not opening new accounts|Abrimos cuando se pueda|We open once/, "dice que el alta sigue cerrada");
  yes(f, new RegExp(`href="https://marketing\\.neuri\\.tech/empezar\\?lang=${lang}" data-cta="marketing header alta"`), "encabezado → crear cuenta");
  for (const plan of ["inicio", "crece", "pro"])
    yes(f, new RegExp(`/empezar\\?lang=${lang}&amp;plan=${plan}" data-cta="marketing plan ${plan}"`), `botón del plan ${plan} → /empezar`);
  yes(f, /Sí\. <a href="https:\/\/marketing\.neuri\.tech\/empezar\?lang=es">Creas tu cuenta|Yes\. <a href="https:\/\/marketing\.neuri\.tech\/empezar\?lang=en">Create your account/, "FAQ: ya se puede");
  yes(f, /no pide tarjeta|needs no card|no card/, "crear la cuenta no pide tarjeta");
  yes(f, /marketing\.neuri\.tech\/demo\?lang=(es|en)/, "el ejemplo sigue a la mano");
  yes(f, /hola@neuri\.tech/, "contacto");
  yes(f, /searchParams\.set\('ref',ref\)/, "?ref de «Hecho con Neuri» pasa a /empezar (MK160)");
}
no("index.html", /neuri.marketing \(pronto\)|neuri.marketing<small>Lista de espera|Contenido · Lista de espera/, "tarjeta de Marketing en neuri.tech con lista de espera");
no("index.html", /<span class="st off"><i><\/i>Not open yet/, "portada EN dice que Marketing no ha abierto");
no("es/index.html", /<span class="st off"><i><\/i>Aún sin abrir/, "portada ES dice que Marketing no ha abierto");
no("en/home/index.html", /Waitlist|waitlist|Will draft your business/, "portada EN de Marketing con lista de espera (qa #62)");
no("404.html", /neuri.marketing \(pronto\)/, "la página 404 dice que Marketing es «pronto»");
no("llms.txt", /Not available yet; waitlist open|IVA incluido|New accounts are not open yet/, "llms.txt viejo");
yes("llms.txt", /Sign-up is open at https:\/\/marketing\.neuri\.tech\/empezar/, "llms.txt con el alta abierta");

if (fails.length) {
  console.error(`✗ t20/t23: ${fails.length}\n- ${fails.join("\n- ")}`);
  process.exit(1);
}
console.log("✓ t20/t23: alta de neuri.marketing abierta en landing, portadas y llms.txt");
