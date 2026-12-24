import AppKit
import FisiGuiKit
import SwiftUI

/// Systemwerk (DESIGN.md): dark, square, one accent for action, selection, link and focus.
enum Ink {
    static let paper = Color(hex: 0x08090A)
    static let panel = Color(hex: 0x121416)
    static let raised = Color(hex: 0x1B1F22)
    static let text = Color(hex: 0xECEEEF)
    static let muted = Color(hex: 0xA9B0B6)
    static let line = Color(hex: 0x2A2E32)
    static let edge = Color(hex: 0x626B75)
    static let accent = Color(hex: 0xB9DCEE)
    static let accentStrong = Color(hex: 0xD9EEF8)
    static let accentPress = Color(hex: 0x8FBDD4)
    static let onAccent = Color(hex: 0x08090A)
    static let danger = Color(hex: 0xFF9D8F)
    static let strict = Color(hex: 0xF0B55A)
    static let ok = Color(hex: 0x7FC79F)
}

enum Radius { static let control: CGFloat = 3 }

extension Color {
    init(hex: UInt32) {
        self.init(.sRGB, red: Double((hex >> 16) & 0xFF) / 255, green: Double((hex >> 8) & 0xFF) / 255, blue: Double(hex & 0xFF) / 255)
    }
}

extension Weight {
    var color: Color { switch self { case .immer: Ink.danger; case .strict: Ink.strict; case .hinweis: Ink.muted } }
    /// Shape and colour differ, so the weight never depends on colour alone.
    var symbol: String { switch self { case .immer: "exclamationmark.octagon"; case .strict: "exclamationmark.triangle"; case .hinweis: "info.circle" } }
}

/// Archivo and Geist Mono from the web UI, registered for this process.
enum Fonts {
    static func register() {
        for url in Bundle.main.urls(forResourcesWithExtension: "woff2", subdirectory: "fonts") ?? [] {
            CTFontManagerRegisterFontsForURL(url as CFURL, .process, nil)
        }
    }

    /// Titles are wider: axis wdth 118.
    static func title(_ size: CGFloat) -> Font {
        let axes: [NSNumber: NSNumber] = [0x7764_7468: 118, 0x7767_6874: 600]
        let descriptor = NSFontDescriptor(name: "ArchivoRoman-Regular", size: size)
            .addingAttributes([NSFontDescriptor.AttributeName(rawValue: kCTFontVariationAttribute as String): axes])
        return Font(NSFont(descriptor: descriptor, size: size) ?? .systemFont(ofSize: size, weight: .semibold))
    }
    static let next = title(28), page = title(22), result = title(17)
    static let section = Font.custom("Archivo-SemiBold", fixedSize: 15)
    static let body = Font.custom("ArchivoRoman-Regular", fixedSize: 13).monospacedDigit()
    static let strong = Font.custom("Archivo-SemiBold", fixedSize: 13).monospacedDigit()
    static let small = Font.custom("ArchivoRoman-Regular", fixedSize: 12).monospacedDigit()
    static let smallStrong = Font.custom("Archivo-SemiBold", fixedSize: 12).monospacedDigit()
    static let tiny = Font.custom("ArchivoRoman-Regular", fixedSize: 11).monospacedDigit()
    static let mono = Font(code(12))

    /// Without contextual alternates: Geist Mono would draw "###" of a Markdown heading as one narrow sign.
    static func code(_ size: CGFloat) -> NSFont {
        let off = ["calt", "liga"].map { [kCTFontOpenTypeFeatureTag as String: $0, kCTFontOpenTypeFeatureValue as String: 0] as [String: Any] }
        let descriptor = NSFontDescriptor(name: "GeistMono-Regular", size: size)
            .addingAttributes([NSFontDescriptor.AttributeName(rawValue: kCTFontFeatureSettingsAttribute as String): off])
        return NSFont(descriptor: descriptor, size: size) ?? .monospacedSystemFont(ofSize: size, weight: .regular)
    }
}
