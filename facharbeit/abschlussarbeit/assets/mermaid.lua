-- Rendert ```mermaid-Blöcke vorab mit mmdc (mermaid-cli) und bindet sie als Bild ein.
-- Aufruf durch scripts/export.sh; Zielordner in MERMAID_DIR, Programm in MMDC.
-- Ohne mmdc bleibt der Block als Code stehen; export.sh meldet das.
local dir = os.getenv("MERMAID_DIR")
local mmdc = os.getenv("MMDC")
local fmt = os.getenv("MERMAID_FORMAT") or "svg"
local n = 0

function CodeBlock(el)
  if not el.classes:includes("mermaid") or not dir or not mmdc or mmdc == "" then return nil end
  n = n + 1
  local src = string.format("%s/diagramm-%d.mmd", dir, n)
  local out = string.format("%s/diagramm-%d.%s", dir, n, fmt)
  local f = assert(io.open(src, "w")); f:write(el.text); f:close()
  local ok = pcall(pandoc.pipe, mmdc, { "-i", src, "-o", out, "-b", "white", "-t", "neutral", "-q" }, "")
  local probe = ok and io.open(out, "r")
  if not probe then
    io.stderr:write(string.format("Mermaid-Diagramm %d ließ sich nicht rendern – Block bleibt als Code stehen.\n", n))
    return nil
  end
  probe:close()
  -- Beschriftung: accTitle aus dem Diagramm, sonst keine (Bild ohne Abbildungszähler).
  local titel = el.text:match("accTitle:%s*([^\n]+)")
  local bild = pandoc.Image(titel and { pandoc.Str(titel) } or {}, out)
  if titel then return pandoc.Figure({ pandoc.Plain({ bild }) }, { pandoc.Plain({ pandoc.Str(titel) }) }) end
  return pandoc.Para({ bild })
end
