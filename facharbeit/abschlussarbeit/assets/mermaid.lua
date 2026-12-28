-- Rendert ```mermaid-Blöcke vorab mit mmdc (mermaid-cli) und bindet sie als Bild ein.
-- Aufruf durch scripts/export.sh; Zielordner in MERMAID_DIR, Programm in MMDC.
-- FISI_SH ist die Shell mit vollständigem Pfad. Ohne mmdc bleibt der Block als Code stehen; export.sh meldet das.
local dir = os.getenv("MERMAID_DIR")
local mmdc = os.getenv("MMDC")
local fmt = os.getenv("MERMAID_FORMAT") or "svg"
-- Nur mit vollständigem Pfad: Ein bloßer Name fände auch ein Programm im Projektordner, unter Windows sogar zuerst.
local function absolute(path)
  return path ~= nil and (path:find("^/") or path:find("^%a:[\\/]")) and path or nil
end
local shell = absolute(os.getenv("FISI_SH"))
local n = 0
local gemeldet = nil

-- Grund und Abhilfe aus der Ausgabe von mmdc; ohne bekannten Fall die erste Fehlerzeile.
local function ursache(text)
  local name, version = text:match("Could not find ([Cc]hrom[%w%-]*) %(ver%. ([%d%.]+)%)")
  if name then
    return "mermaid-cli ist installiert, findet aber seinen Browser nicht (" .. name .. ").",
      "Im Terminal „npx puppeteer browsers install " .. name:lower() .. "@" .. version .. "“ ausführen; das lädt den Browser "
      .. "herunter. Oder PUPPETEER_EXECUTABLE_PATH auf ein installiertes Google Chrome setzen und das Programm neu starten."
  end
  if text:find("Could not find [Cc]hrom") or text:find("launch the browser") then
    return "mermaid-cli kann seinen Browser nicht starten.",
      "PUPPETEER_EXECUTABLE_PATH auf ein installiertes Google Chrome setzen und das Programm neu starten."
  end
  local zeile = text:match("[^\n]*Error[^\n]*") or text:match("%S[^\n]*") or "mmdc nennt keinen Grund."
  return zeile, "Den Mermaid-Block im Markdown auf Schreibfehler prüfen."
end

function CodeBlock(el)
  if not el.classes:includes("mermaid") or not dir or not mmdc or mmdc == "" then return nil end
  if not shell or not absolute(mmdc) then
    io.stderr:write("Export abgebrochen: Kein vollständiger Pfad zu sh oder mmdc (FISI_SH, MMDC). Nichts geschrieben.\n")
    os.exit(2)
  end
  n = n + 1
  local src = string.format("%s/diagramm-%d.mmd", dir, n)
  local out = string.format("%s/diagramm-%d.%s", dir, n, fmt)
  local f = assert(io.open(src, "w")); f:write(el.text); f:close()
  -- Eigene feste Einstellungen statt gefundener, und nicht im Arbeitsordner: Puppeteer führt dort und in den Ordnern
  -- darüber .puppeteerrc.cjs, puppeteer.config.js u. a. aus.
  local einstellungen = dir .. "/mermaid.json"
  f = assert(io.open(einstellungen, "w")); f:write('{"securityLevel": "strict"}'); f:close()
  -- Über sh, damit stderr mitkommt: pandoc.pipe liefert nur stdout, der Grund steht aber auf stderr.
  local ok, ausgabe = pcall(pandoc.pipe, shell, { "-c", 'cd / && exec "$0" "$@" 2>&1', mmdc,
    "-c", einstellungen, "-i", src, "-o", out, "-b", "white", "-t", "neutral", "-q" }, "")
  local probe = ok and io.open(out, "r")
  if not probe then
    io.stderr:write(string.format("Mermaid-Diagramm %d ließ sich nicht rendern – Block bleibt als Code stehen.\n", n))
    local text = ok and ausgabe or (type(ausgabe) ~= "string" and ausgabe.output) or tostring(ausgabe)
    local grund, abhilfe = ursache(text)
    if grund ~= gemeldet then
      io.stderr:write("Grund: " .. grund .. "\nAbhilfe: " .. abhilfe .. "\n")
      gemeldet = grund
    end
    return nil
  end
  probe:close()
  -- Beschriftung: accTitle aus dem Diagramm, sonst keine (Bild ohne Abbildungszähler).
  local titel = el.text:match("accTitle:%s*([^\n]+)")
  local bild = pandoc.Image(titel and { pandoc.Str(titel) } or {}, out)
  if titel then return pandoc.Figure({ pandoc.Plain({ bild }) }, { pandoc.Plain({ pandoc.Str(titel) }) }) end
  return pandoc.Para({ bild })
end
