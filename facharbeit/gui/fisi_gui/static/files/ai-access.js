// The block "KI" in "Deine Dateien": endpoint, key and model.
import { offered } from "../backend/backend.js";
import { field, h, input, notice, segmented, toast } from "../ui.js";

// Endpoint, key and model for an API provider (web and iPhone). Stored only on this device.
/** @param {() => void} redraw   draws the view around this block again */
export function aiAccess({ backend, state, renderChrome }, redraw) {
  const saved = backend.aiSettings();
  const msg = h("div", { "aria-live": "polite" });
  const format = segmented("format", [["openai", "OpenAI-kompatibel"], ["anthropic", "Anthropic"]], saved?.format || "openai", "Schnittstelle");
  const endpoint = input("endpoint", { value: saved?.endpoint || "", type: "url", inputmode: "url",
    placeholder: "https://mein-server.example/v1", autocapitalize: "off", autocomplete: "off", spellcheck: "false" });
  const key = input("key", { type: "password", autocomplete: "off", autocapitalize: "off", spellcheck: "false",
    placeholder: saved ? "Gespeichert. Leer lassen, um ihn zu behalten." : "Schlüssel Deines Anbieters" });
  const model = input("model", { value: saved?.model || "", placeholder: "Modellname beim Anbieter", autocapitalize: "off", spellcheck: "false" });
  const apply = async () => { state.info = offered(await backend.state(), backend.can); state.panes.clear(); renderChrome(); };
  const values = () => ({ format: format.querySelector("input:checked")?.value || "openai", endpoint: endpoint.value,
    key: key.value.trim(), model: model.value });   // empty: the backend keeps the stored key, but only for the same server
  const form = h("form", { class: "form", novalidate: true }, format,
    h("p", { class: "field-hint", text: "OpenAI-kompatibel: Basis-URL wie in den OpenAI-SDKs, meist mit /v1 am Ende; die App hängt /chat/completions an. Anthropic: https://api.anthropic.com oder ein Proxy mit /v1/messages." }),
    h("div", { class: "fields" },
      field("Endpunkt", endpoint, { hint: "Nur https. Muss vom Gerät erreichbar sein und Anfragen aus der App erlauben (CORS)." }),
      field("API-Key", key, { hint: "Bleibt nur auf diesem Gerät und geht nur an den Endpunkt oben. Trägst Du einen anderen Server ein, musst Du den Key neu eingeben." }),
      field("Modell", model, { hint: "Der Modellname, den Dein Endpunkt erwartet." })),
    h("div", { class: "actions" },
      h("button", { type: "submit", class: "btn is-primary", text: "Speichern und testen" }),
      ...(saved ? [h("button", { type: "button", class: "btn", text: "Zugang löschen", onclick: async () => {
        backend.clearAiSettings(); await apply(); redraw(); toast("KI-Zugang gelöscht");
      } })] : [])));
  form.addEventListener("submit", async ev => {
    ev.preventDefault();
    const submit = form.querySelector('[type="submit"]');
    submit.disabled = true;
    msg.replaceChildren(notice("Teste den Zugang …"));
    try {
      const s = backend.saveAiSettings(values());
      key.value = "";
      await apply();
      try {
        const r = await backend.testAiSettings(s);
        msg.replaceChildren(notice(`Gespeichert und getestet: ${r.model} antwortet.`, { sub: "Unter „Weg zur Prüfung“ steht an jedem Schritt jetzt „Mit KI“." }));
      } catch (e) {
        msg.replaceChildren(notice(`Gespeichert, aber der Test schlug fehl: ${e.message}`, { error: true }));
      }
    } catch (e) {
      msg.replaceChildren(notice(e.message, { error: true }));
    } finally { submit.disabled = false; }
  });
  const enabled = !saved || backend.aiEnabled();
  return [h("h3", { text: "KI" }),
    saved ? h("button", { type: "button", class: "btn", text: enabled ? "KI ausschalten" : "KI einschalten",
      onclick: async () => { backend.enableAi(!enabled); await apply(); redraw(); } }) : null,
    h("p", { class: "aside-line", text: saved
      ? `Eingerichtet: ${state.info.claude || "KI ausgeschaltet"}. Jede Anfrage kostet je nach Endpunkt Geld; abgerechnet wird über Deinen Key.`
      : "Für die Hilfe der KI brauchst Du einen Endpunkt und einen API-Key. Ohne laufen nur die Prüfungen." }),
    form, msg];
}
