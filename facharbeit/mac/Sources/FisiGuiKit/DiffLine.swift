import Foundation

/// One line of a comparison between the file and the own text.
public nonisolated struct DiffLine: Sendable, Equatable {
    public enum Kind: Sendable { case same, theirs, mine, gap }
    public let kind: Kind
    public let text: String
    public init(_ kind: Kind, _ text: String) { (self.kind, self.text) = (kind, text) }

    /// Changed lines with `context` equal lines around them; longer equal stretches become one line "gap".
    public static func compare(theirs: String, mine: String, context: Int = 1) -> [DiffLine] {
        func lines(_ text: String) -> [String] { text.isEmpty ? [] : text.split(separator: "\n", omittingEmptySubsequences: false).map(String.init) }
        let old = lines(theirs), new = lines(mine)
        var removed = Set<Int>(), inserted = Set<Int>()
        for change in new.difference(from: old) {
            switch change {
            case .remove(let offset, _, _): removed.insert(offset)
            case .insert(let offset, _, _): inserted.insert(offset)
            }
        }
        var all: [DiffLine] = [], i = 0, j = 0
        while i < old.count || j < new.count {
            if i < old.count, removed.contains(i) { all.append(DiffLine(.theirs, old[i])); i += 1 }
            else if j < new.count, inserted.contains(j) { all.append(DiffLine(.mine, new[j])); j += 1 }
            else if i < old.count, j < new.count { all.append(DiffLine(.same, new[j])); i += 1; j += 1 }
            else { break }
        }
        let changed = all.indices.filter { all[$0].kind != .same }
        var near = Set<Int>()
        for c in changed { near.formUnion(max(0, c - context)...min(all.count - 1, c + context)) }
        var out: [DiffLine] = [], skipped = 0
        func close() { if skipped > 0 { out.append(DiffLine(.gap, skipped == 1 ? "1 gleiche Zeile" : "\(skipped) gleiche Zeilen")); skipped = 0 } }
        for (n, line) in all.enumerated() {
            if near.contains(n) { close(); out.append(line) } else { skipped += 1 }
        }
        close()
        return out
    }
}
