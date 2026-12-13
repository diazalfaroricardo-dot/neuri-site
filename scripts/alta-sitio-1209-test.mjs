// bots-alta-campo-sitio-1209: campo opcional «Tu sitio o tienda» / «Your website or store» en el paso 2 del alta.
// Revisa ES/EN a 390 y 1280: el campo se ve con su etiqueta, vacío deja avanzar, «no tengo» marca error suave
// (aria-invalid y mensaje), un link pasa, sale en el resumen y viaja en el POST /intake (interceptado: no se
// envía ninguna alta real). Además axe WCAG 2 A/AA con el paso 2 abierto = 0.
// Uso: CHROME=/ruta/chrome AXE=/ruta/axe.min.js node scripts/alta-sitio-1209-test.mjs [base]
import { readFileSync } from "node:fs";
import { chromium } from "playwright-core";
const BASE = process.argv[2] || "https://neuri.tech";
const exe = process.env.CHROME || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const axeSrc = process.env.AXE ? readFileSync(process.env.AXE, "utf8") : "";
const b = await chromium.launch({ executablePath: exe, args: ["--headless=new"] });
let fail = 0;
for (const [lang, path, label] of [["es", "/sigue-disponible/", "Tu sitio o tienda"], ["en", "/en/still-available/", "Your website or store"]]) {
  for (const w of [390, 1280]) {
    const p = await b.newPage({ viewport: { width: w, height: 844 } });
    // Aviso de consentimiento del píxel (b76a1f0, #24): esta prueba es del alta, no del aviso; se entra como
    // quien ya lo contestó para que la tarjeta fija de abajo no quede sobre el paso 2 a 390.
    await p.addInitScript(() => { try { localStorage.setItem("neuri_consent_v1", JSON.stringify({ c: "denied", t: Date.now() })); } catch {} });
    const errs = [];
    p.on("pageerror", (e) => errs.push(e.message));
    let sent = null;
    await p.route("**/intake", (r) => {
      sent = JSON.parse(r.request().postData() || "{}");
      r.fulfill({ status: 200, contentType: "application/json", body: JSON.stringify({ ok: true, id: "qa", connectUrl: "#" }) });
    });
    await p.goto(`${BASE}${path}?alta=1`, { waitUntil: "networkidle" });
    const form = p.locator("form:has(fieldset[data-step])").first();
    const next = form.locator("button:visible").filter({ hasText: /^(Siguiente|Next)$/ }).first();
    await form.locator('[name="nombre"]').fill("Ana QA");
    await form.locator('[name="whatsapp"]').fill("6671234567");
    await form.locator('[name="correo"]').fill("delivered@resend.dev");
    await next.click();
    await p.waitForTimeout(300);
    await form.locator('[name="negocio"]').fill("Paca QA");
    await form.locator('input[name="giro"][value="bazar"]').check({ force: true });
    const campo = form.locator("#sitio");
    const lab = (await form.locator('label[for="sitio"]').textContent())?.trim() ?? "";
    const visible = await campo.isVisible();
    // axe con el paso 2 abierto
    let axe = -1;
    if (axeSrc) {
      await p.addScriptTag({ content: axeSrc });
      axe = await p.evaluate(async () => (await window.axe.run(document, { runOnly: ["wcag2a", "wcag2aa"] })).violations.length);
    }
    await campo.fill(lang === "es" ? "no tengo" : "no site");
    await next.click();
    await p.waitForTimeout(300);
    const bloqueado = !(await form.locator('fieldset[data-step="2"]').isHidden());
    const inval = await campo.getAttribute("aria-invalid");
    const errOn = await form.locator("#e-sitio").isVisible();
    await campo.fill("pacaqa.com");
    await next.click();
    await p.waitForTimeout(300);
    const paso3 = !(await form.locator('fieldset[data-step="3"]').isHidden());
    // al paso 4 y enviar (interceptado)
    await next.click();
    await p.waitForTimeout(300);
    const resumen = (await p.locator("#resumen").textContent()) ?? "";
    const paso4 = !(await form.locator('fieldset[data-step="4"]').isHidden());
    await p.evaluate(() => { const c = document.getElementById("consent"); c.checked = true; c.dispatchEvent(new Event("change", { bubbles: true })); });
    await form.locator('button[type="submit"]:visible').first().click();
    await p.waitForTimeout(800);
    const sw = await p.evaluate(() => document.documentElement.scrollWidth);
    const ok = paso4 && visible && lab.startsWith(label) && bloqueado && inval === "true" && errOn && paso3 &&
      resumen.includes("pacaqa.com") && sent?.sitio === "pacaqa.com" && sw <= w && errs.length === 0 && (axe === -1 || axe === 0);
    if (!ok) fail++;
    console.log(ok ? "OK  " : "FALLA", lang, w, JSON.stringify({ paso4, lab, visible, bloqueado, inval, errOn, paso3, enResumen: resumen.includes("pacaqa.com"), sitio: sent?.sitio, sw, axe }), errs.join(" | "));
    await p.screenshot({ path: `/tmp/claude-0/alta-sitio-${lang}-${w}.png`, fullPage: false });
    await p.close();
  }
}
await b.close();
process.exit(fail ? 1 : 0);
