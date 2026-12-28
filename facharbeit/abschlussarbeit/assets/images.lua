-- The only way local files get into an export: images the document refers to.
-- Every local image must really be one, so ![x](some/private-notes.txt) is refused.
--   PDF:  the image is copied into MEDIA_DIR, the only folder Typst may read (typst --root).
--   HTML: the image becomes a data URI. pandoc's --embed-resources would also embed
--         whatever <iframe>, <script> or "css:" in the front matter point to.
--   DOCX: pandoc embeds the image itself; here it is only checked.
local media_dir = os.getenv("MEDIA_DIR")
local is_html = FORMAT:match("^html") ~= nil
local is_typst = FORMAT:match("^typst") ~= nil
local count = 0

local function is_image(data)
  local head = data:sub(1, 4096)
  if head:find("^\137PNG") or head:find("^\255\216\255") or head:find("^GIF8") or head:find("^%%PDF%-")
    or head:find("^RIFF....WEBP") or head:find("^BM") or head:find("^II%*%z") or head:find("^MM%z%*")
    or head:find("^\1%z%z%z") or head:find("^\215\205\198\154") then -- EMF, WMF
    return true
  end
  -- SVG: only an XML declaration, comments or a doctype may come before the root element.
  local rest = head:gsub("^\239\187\191", ""):gsub("<%?.-%?>", ""):gsub("<!%-%-.-%-%->", ""):gsub("<!DOCTYPE[^>]*>", "")
  return rest:find("^%s*<svg[%s>]") ~= nil or rest:find("^%s*<svg:svg[%s>]") ~= nil
end

local ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"

-- pandoc.mediabag.make_data_uri needs pandoc 3.7.1; older versions are still in use.
local function base64(data)
  local out = {}
  for i = 1, #data, 3 do
    local a, b, c = data:byte(i, i + 2)
    local n = a * 65536 + (b or 0) * 256 + (c or 0)
    local function digit(shift)
      local k = (n >> shift) & 63
      return ALPHABET:sub(k + 1, k + 1)
    end
    out[#out + 1] = digit(18) .. digit(12) .. (b and digit(6) or "=") .. (c and digit(0) or "=")
  end
  return table.concat(out)
end

local function refuse(src)
  io.stderr:write("Export abgebrochen: „" .. src .. "“ ist als Bild eingebunden, aber keine Bilddatei. Nichts geschrieben.\n")
  os.exit(2)
end

-- Only a program given by its absolute path: a bare name could be found in the project folder, on Windows even first.
local function absolute(path)
  return path ~= nil and (path:find("^/") or path:find("^%a:[\\/]")) and path or nil
end

-- Set by export.sh for a run of the AI: every image then has to lie in the project folder.
local checker = os.getenv("BILD_PRUEFER")
local python = absolute(os.getenv("BILD_PYTHON"))
if checker and not python then
  io.stderr:write("Export abgebrochen: Kein vollständiger Pfad zu Python (BILD_PYTHON), Bilder nicht prüfbar. Nichts geschrieben.\n")
  os.exit(2)
end

-- Drawn by mermaid.lua a moment ago, in the temporary folder of this export.
local function own_diagram(src)
  local dir = os.getenv("MERMAID_DIR")
  return dir ~= nil and src:sub(1, #dir + 10) == dir .. "/diagramm-" and not src:find("..", 1, true)
end

-- New address of an image, or nil if it stays as it is.
local function resolve(src)
  local remote = src:find("^%a[%w+.-]+:") or src:find("^//")
  local file = src:find("^[Ff][Ii][Ll][Ee]:")
  if remote and not file and not (is_html and src:find("^[Hh][Tt][Tt][Pp][Ss]?:")) then return nil end
  if checker and (not remote or file) and not own_diagram(src) then
    local inside = pcall(pandoc.pipe, python, { checker, "bild", os.getenv("BILD_ORDNER") or ".", src }, "")
    if not inside then
      io.stderr:write("Export abgebrochen: Das Bild „" .. src .. "“ liegt nicht im Projektordner. Nichts geschrieben.\n")
      os.exit(2)
    end
  end
  local ok, mime, data = pcall(pandoc.mediabag.fetch, src)
  if not ok or not data then return nil end -- missing files are reported by check_ressourcen.py
  if not is_image(data) then
    if remote and not file then return nil end
    refuse(src)
  end
  if is_html then
    return "data:" .. (mime or "application/octet-stream"):gsub("%s", "") .. ";base64," .. base64(data)
  end
  if is_typst and media_dir then
    count = count + 1
    local ext = src:match("%.(%w+)$") or "png"
    local name = string.format("bild-%d.%s", count, ext:lower())
    local out = assert(io.open(media_dir .. "/" .. name, "wb"))
    out:write(data)
    out:close()
    return name
  end
  return nil
end

function Image(img)
  local src = resolve(img.src)
  if not src then return nil end
  img.src = src
  return img
end

local function raw(el)
  if not is_html or el.format ~= "html" then return nil end
  el.text = el.text:gsub("(<[Ii][Mm][Gg]%f[%s][^>]-%f[%w][Ss][Rr][Cc]%s*=%s*)([\"'])(.-)%2", function(before, quote, src)
    return before .. quote .. (resolve(src) or src) .. quote
  end)
  return el
end

RawInline = raw
RawBlock = raw
