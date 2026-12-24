// swift-tools-version: 6.2
import PackageDescription

let package = Package(
    name: "FisiGui",
    platforms: [.macOS(.v26)],
    targets: [
        // Server, API client and the shared JavaScript core. No SwiftUI, so tests run without the app.
        .target(name: "FisiGuiKit", swiftSettings: [.defaultIsolation(MainActor.self)]),
        .executableTarget(
            name: "FisiGui",
            dependencies: ["FisiGuiKit"],
            swiftSettings: [.defaultIsolation(MainActor.self)]
        ),
        .testTarget(name: "FisiGuiKitTests", dependencies: ["FisiGuiKit"], swiftSettings: [.defaultIsolation(MainActor.self)]),
    ]
)
