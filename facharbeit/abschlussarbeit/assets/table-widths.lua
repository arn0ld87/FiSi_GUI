-- Column widths for tables, derived from cell contents.
--
-- Pandoc turns a pipe table into relative widths only when one source line is
-- longer than --columns; the widths then come from the dash counts of the
-- separator row. `|---|---|---|` yields equal columns, so a one-digit "Nr."
-- column is as wide as a prose column, and whether that happens depends on
-- the line length. This filter makes the result independent of it.
--
-- Rule: weight = longest cell text in the column, capped at CAP characters but
-- never below the longest word, plus PAD characters for the cell padding. Short columns stay
-- narrow, prose columns share the rest equally.
-- A table of only short cells stays compact instead of stretching over the page. Tables whose dash counts are
-- deliberately unequal (e.g. `|--|--------|`) keep the widths the author set.

local CAP = 30
local PAD = 6
local FULL = 80 -- weights summing to less than this leave the table narrower than the page

local function text(x)
  return pandoc.utils.stringify(x)
end

local function longest_word(s)
  local m = 0
  for w in s:gmatch("%S+") do
    if utf8.len(w) and utf8.len(w) > m then m = utf8.len(w) end
  end
  return m
end

function Table(tbl)
  local specs = tbl.colspecs
  local n = #specs
  if n < 2 then return nil end

  -- Keep widths the author set explicitly (unequal dash counts).
  local first = specs[1][2]
  for i = 2, n do
    if specs[i][2] ~= first then return nil end
  end

  local len, word = {}, {}
  for i = 1, n do len[i], word[i] = 0, 0 end

  local function scan(rows)
    for _, row in ipairs(rows) do
      for i, cell in ipairs(row.cells) do
        if i <= n then
          local s = text(cell.contents)
          len[i] = math.max(len[i], utf8.len(s) or #s)
          word[i] = math.max(word[i], longest_word(s))
        end
      end
    end
  end
  scan(tbl.head.rows)
  for _, body in ipairs(tbl.bodies) do
    scan(body.head)
    scan(body.body)
  end

  local weight, total = {}, 0
  for i = 1, n do
    weight[i] = math.max(math.min(len[i], CAP), word[i]) + PAD
    total = total + weight[i]
  end
  for i = 1, n do
    specs[i][2] = weight[i] / math.max(total, FULL)
  end
  tbl.colspecs = specs
  return tbl
end
