-- A paragraph "Tabelle 3: …" directly above a table is its caption. Typst only sees a
-- paragraph and may leave it alone at the end of a page, so hand it to
-- fisi-tabellentitel (fisi.typ), which keeps it on the page where the table starts.
-- PDF only. "N" and "N+1" are the unfilled numbers of the templates.
local function is_caption(block)
  if block.t ~= "Para" then return false end
  local text = pandoc.utils.stringify(block):gsub("\194\160", " ")
  local number = text:match("^%s*Tabelle%s*([%dN+]+)%s*:") or text:match("^%s*Tab%.%s*([%dN+]+)%s*:")
  return number ~= nil
end

function Blocks(blocks)
  local out = pandoc.Blocks({})
  for i, block in ipairs(blocks) do
    local following = blocks[i + 1]
    if following and following.t == "Table" and is_caption(block) then
      out:insert(pandoc.RawBlock("typst", "#fisi-tabellentitel["))
      out:insert(block)
      out:insert(pandoc.RawBlock("typst", "]"))
    else
      out:insert(block)
    end
  end
  return out
end
