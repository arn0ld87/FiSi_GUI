-- Pandoc assigns equal widths to long pipe tables with equal dash counts,
-- even when one column contains only row numbers. Size these and auto-sized
-- tables by content, preserving non-uniform widths supplied by Pandoc.
local CAP = 30 -- a long identifier must leave room for the other columns
local PAD = 6
local FULL = 80 -- keep small tables compact

function Table(tbl)
  local specs = tbl.colspecs
  if #specs < 2 then return nil end
  local widths = {}
  for i, spec in ipairs(specs) do
    if spec[2] ~= specs[1][2] then return nil end
    widths[i] = PAD
  end

  local function scan(rows)
    for _, row in ipairs(rows) do
      -- A spanning cell cannot be attributed to a single column.
      if #row.cells ~= #specs then return false end
      for i, cell in ipairs(row.cells) do
        if cell.col_span ~= 1 or cell.row_span ~= 1 then return false end
        local text = pandoc.utils.stringify(cell.contents)
        widths[i] = math.max(widths[i], math.min(utf8.len(text), CAP) + PAD)
      end
    end
    return true
  end

  if not scan(tbl.head.rows) or not scan(tbl.foot.rows) then return nil end
  for _, body in ipairs(tbl.bodies) do
    if not scan(body.head) or not scan(body.body) then return nil end
  end

  local total = 0
  for _, width in ipairs(widths) do total = total + width end
  for i, width in ipairs(widths) do
    specs[i][2] = width / math.max(total, FULL)
  end
  tbl.colspecs = specs
  return tbl
end
