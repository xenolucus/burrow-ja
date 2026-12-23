import CryptoKit
import Foundation
import SwiftUI

/// Updates the Mole engine without waiting for a Burrow JA release.
///
/// The new engine lives in Application Support, because the app bundle is signed and must not change.
/// It is used only while it is newer than the bundled engine, so a Burrow JA update that bundles a
/// newer Mole takes over again by itself. The two binaries are checked against the release's
/// SHA256SUMS; the scripts come from the same tag over HTTPS, as the release has no sum for them. The parser strings are checked as CI does, and `mole --version` must report the new version
/// before anything is swapped in.
enum MoleUpdate {
    static let repo = "tw93/Mole"

    /// Mole text that Burrow's parsers read. A Mole without them would show wrong results.
    static let parserText = [
        "Potential space", "Would remove", "Files to be removed:", "Personal data to remove:",
        "Dry run complete", "Select Artifacts to Purge", "Select apps to slim", "System caches need sudo",
    ]

    /// `~/Library/Application Support/Burrow JA/Mole`
    static var installRoot: URL {
        FileManager.default.urls(for: .applicationSupportDirectory, in: .userDomainMask)[0]
            .appendingPathComponent("Burrow JA/Mole", isDirectory: true)
    }

    /// The engine the app runs: the updated copy when it is installed and newer than the bundled one.
    static var activeRoot: URL {
        guard let installed = installedVersion, isNewer(installed, than: bundledVersion ?? "0") else {
            return Mole.bundledRoot
        }
        return installRoot
    }

    static var installedVersion: String? {
        let exe = installRoot.appendingPathComponent("mole").path
        guard FileManager.default.isExecutableFile(atPath: exe) else { return nil }
        return readVersion(installRoot)
    }

    static var bundledVersion: String? { readVersion(Mole.bundledRoot) }

    static var architecture: String {
        #if arch(arm64)
        "arm64"
        #else
        "amd64"
        #endif
    }

    static func readVersion(_ root: URL) -> String? {
        (try? String(contentsOf: root.appendingPathComponent("VERSION"), encoding: .utf8))?
            .trimmingCharacters(in: .whitespacesAndNewlines)
    }

    /// Compares dotted versions numerically: 1.10.0 is newer than 1.9.0.
    static func isNewer(_ candidate: String, than current: String) -> Bool {
        let new = numbers(candidate), old = numbers(current)
        for index in 0..<max(new.count, old.count) {
            let a = index < new.count ? new[index] : 0
            let b = index < old.count ? old[index] : 0
            if a != b { return a > b }
        }
        return false
    }

    static func numbers(_ text: String) -> [Int] {
        text.split { !("0"..."9").contains($0) }.compactMap { Int($0) }
    }

    /// The SHA256SUMS format is "<hash>  <name>", one per line; some tools prefix the name with "*".
    static func parseSums(_ text: String) -> [String: String] {
        var sums: [String: String] = [:]
        for line in text.split(whereSeparator: \.isNewline) {
            let parts = line.split(separator: " ")
            guard parts.count == 2 else { continue }
            let name = String(parts[1]).trimmingCharacters(in: CharacterSet(charactersIn: "*"))
            sums[name] = String(parts[0]).lowercased()
        }
        return sums
    }

    static func digest(_ data: Data) -> String {
        SHA256.hash(data: data).map { String(format: "%02x", $0) }.joined()
    }

    /// The parser text that is missing from a Mole tree, if any. Empty means it can be used.
    static func missingParserText(in root: URL) -> [String] {
        var text = ""
        if let walker = FileManager.default.enumerator(at: root, includingPropertiesForKeys: nil) {
            for case let file as URL in walker where file.pathExtension == "sh" {
                text += (try? String(contentsOf: file, encoding: .utf8)) ?? ""
            }
        }
        return parserText.filter { !text.contains($0) }
    }

    // MARK: - Release

    struct Release: Sendable, Equatable {
        let version: String
        let tag: String
        let binaryURL: URL
        let analyzerURL: URL
        let sumsURL: URL
        let sourceURL: URL
    }

    private struct APIRelease: Decodable {
        struct Asset: Decodable {
            let name: String
            let browserDownloadURL: URL
            enum CodingKeys: String, CodingKey { case name, browserDownloadURL = "browser_download_url" }
        }
        let tagName: String
        let assets: [Asset]
        enum CodingKeys: String, CodingKey { case tagName = "tag_name", assets }
    }

    static func latestRelease() async throws -> Release {
        let url = URL(string: "https://api.github.com/repos/\(repo)/releases/latest")!
        let api = try JSONDecoder().decode(APIRelease.self, from: try await fetch(url))
        func asset(_ name: String) throws -> URL {
            guard let found = api.assets.first(where: { $0.name == name }) else { throw UpdateError.missingAsset(name) }
            return found.browserDownloadURL
        }
        let tag = api.tagName
        return Release(
            version: String(tag.drop { !$0.isNumber }),
            tag: tag,
            binaryURL: try asset("status-darwin-\(architecture)"),
            analyzerURL: try asset("analyze-darwin-\(architecture)"),
            sumsURL: try asset("SHA256SUMS"),
            sourceURL: URL(string: "https://api.github.com/repos/\(repo)/tarball/\(tag)")!
        )
    }

    // MARK: - Install

    /// Downloads, checks and installs `release`. Runs off the main thread; throws before touching the
    /// installed engine when any check fails.
    static func install(_ release: Release) async throws {
        guard !Mole.hasRunning else { throw UpdateError.busy }
        let fm = FileManager.default
        let work = fm.temporaryDirectory.appendingPathComponent("burrow-ja-mole-\(UUID().uuidString)", isDirectory: true)
        try fm.createDirectory(at: work, withIntermediateDirectories: true)
        defer { try? fm.removeItem(at: work) }

        let sums = parseSums(String(decoding: try await fetch(release.sumsURL), as: UTF8.self))
        let binary = try await fetch(release.binaryURL)
        let analyzer = try await fetch(release.analyzerURL)
        try verify(binary, name: "status-darwin-\(architecture)", sums: sums)
        try verify(analyzer, name: "analyze-darwin-\(architecture)", sums: sums)

        let archive = work.appendingPathComponent("source.tgz")
        try await fetch(release.sourceURL).write(to: archive)
        let source = work.appendingPathComponent("source", isDirectory: true)
        try fm.createDirectory(at: source, withIntermediateDirectories: true)
        try untar(archive, into: source)

        let staging = work.appendingPathComponent("Mole", isDirectory: true)
        try fm.createDirectory(at: staging, withIntermediateDirectories: true)
        for name in ["bin", "lib", "mole", "LICENSE"] {
            try fm.copyItem(at: source.appendingPathComponent(name), to: staging.appendingPathComponent(name))
        }
        try Data((release.version + "\n").utf8).write(to: staging.appendingPathComponent("VERSION"))
        let bin = staging.appendingPathComponent("bin", isDirectory: true)
        try binary.write(to: bin.appendingPathComponent("status-go"))
        try analyzer.write(to: bin.appendingPathComponent("analyze-go"))
        for name in ["status-go", "analyze-go"] {
            try fm.setAttributes([.posixPermissions: 0o755], ofItemAtPath: bin.appendingPathComponent(name).path)
        }
        try fm.setAttributes([.posixPermissions: 0o755], ofItemAtPath: staging.appendingPathComponent("mole").path)

        let missing = missingParserText(in: staging)
        guard missing.isEmpty else { throw UpdateError.parserText(missing) }
        try smokeTest(staging, version: release.version)

        guard !Mole.hasRunning else { throw UpdateError.busy }
        try fm.createDirectory(at: installRoot.deletingLastPathComponent(), withIntermediateDirectories: true)
        if fm.fileExists(atPath: installRoot.path) {
            _ = try fm.replaceItemAt(installRoot, withItemAt: staging)
        } else {
            try fm.moveItem(at: staging, to: installRoot)
        }
    }

    /// Removes the updated copy, so the bundled engine is used again.
    static func revert() throws {
        guard !Mole.hasRunning else { throw UpdateError.busy }
        if FileManager.default.fileExists(atPath: installRoot.path) {
            try FileManager.default.removeItem(at: installRoot)
        }
    }

    private static func fetch(_ url: URL) async throws -> Data {
        var request = URLRequest(url: url, timeoutInterval: 120)
        request.setValue("Burrow JA", forHTTPHeaderField: "User-Agent")
        let (data, response) = try await URLSession.shared.data(for: request)
        if let http = response as? HTTPURLResponse, !(200..<300).contains(http.statusCode) {
            throw UpdateError.http(http.statusCode)
        }
        return data
    }

    private static func verify(_ data: Data, name: String, sums: [String: String]) throws {
        guard let expected = sums[name], digest(data) == expected else { throw UpdateError.checksum(name) }
    }

    private static func untar(_ archive: URL, into directory: URL) throws {
        let tar = Process()
        tar.executableURL = URL(fileURLWithPath: "/usr/bin/tar")
        tar.arguments = ["-xzf", archive.path, "-C", directory.path, "--strip-components=1"]
        try tar.run()
        tar.waitUntilExit()
        guard tar.terminationStatus == 0 else { throw UpdateError.tar(tar.terminationStatus) }
    }

    /// Runs the new engine's `--version`. A broken script fails here, not when the user cleans.
    private static func smokeTest(_ root: URL, version: String) throws {
        let mole = Process()
        let out = Pipe()
        mole.executableURL = root.appendingPathComponent("mole")
        mole.arguments = ["--version"]
        mole.environment = Mole.environment(tty: false)
        mole.standardInput = FileHandle.nullDevice
        mole.standardOutput = out
        mole.standardError = FileHandle.nullDevice
        try mole.run()
        let text = String(decoding: out.fileHandleForReading.readDataToEndOfFile(), as: UTF8.self)
        mole.waitUntilExit()
        guard mole.terminationStatus == 0, text.contains("Mole version \(version)") else {
            throw UpdateError.smokeTest(version)
        }
    }
}

enum UpdateError: LocalizedError {
    case http(Int)
    case missingAsset(String)
    case checksum(String)
    case parserText([String])
    case smokeTest(String)
    case tar(Int32)
    case busy

    var errorDescription: String? {
        switch self {
        case .http(let code): "GitHub から取得できませんでした（\(code)）。"
        case .missingAsset(let name): "リリースに \(name) がありません。"
        case .checksum(let name): "\(name) の検証に失敗したため、更新を中止しました。"
        case .parserText(let items): "新しい Mole に必要な文言がありません（\(items.joined(separator: "、"))）。更新を中止しました。"
        case .smokeTest(let version): "Mole \(version) が起動しませんでした。現在の版は変わっていません。"
        case .tar(let code): "展開に失敗しました（tar \(code)）。"
        case .busy: "Mole が実行中のため、今は更新できません。終わってから行ってください。"
        }
    }
}

/// Shows the engine version and offers to check for, install, or revert to the bundled Mole.
struct MoleUpdateCard: View {
    @ViewState private var latest: MoleUpdate.Release?
    @ViewState private var message = ""
    @ViewState private var busy = false

    var body: some View {
        GlowCard(glow: .sage, style: .rim, padding: 22) {
            HStack(alignment: .top, spacing: 24) {
                VStack(alignment: .leading, spacing: 6) {
                    Text("Mole エンジン").cardTitle()
                    Text(currentLabel).caption()
                    if !message.isEmpty {
                        Text(message).caption()
                    }
                }
                Spacer()
                VStack(alignment: .trailing, spacing: 8) {
                    Button("最新版を確認") { check() }
                        .buttonStyle(.pillSecondary)
                        .disabled(busy)
                    if let latest, MoleUpdate.isNewer(latest.version, than: MoleUpdate.activeVersion) {
                        Button("Mole \(latest.version) に更新") { install(latest) }
                            .buttonStyle(.pill)
                            .disabled(busy)
                    }
                    if MoleUpdate.installedVersion != nil {
                        Button("同梱版に戻す") { revert() }
                            .buttonStyle(.pillSecondary)
                            .disabled(busy)
                    }
                }
            }
        }
    }

    private var currentLabel: String {
        let source = MoleUpdate.activeRoot == MoleUpdate.installRoot ? "更新版" : "同梱版"
        return "使用中: \(source) \(Mole.version)。Mole の掃除はこの版で動きます。"
    }

    private func check() {
        busy = true
        message = "確認中…"
        Task {
            do {
                let release = try await MoleUpdate.latestRelease()
                latest = release
                message = MoleUpdate.isNewer(release.version, than: MoleUpdate.activeVersion)
                    ? "新しい版 \(release.version) があります。" : "最新版を使っています。"
            } catch {
                message = error.localizedDescription
            }
            busy = false
        }
    }

    private func install(_ release: MoleUpdate.Release) {
        busy = true
        message = "Mole \(release.version) を取得して確認しています…"
        Task {
            do {
                try await Task.detached { try await MoleUpdate.install(release) }.value
                message = "Mole \(release.version) に更新しました。次の掃除から使われます。"
                latest = nil
            } catch {
                message = error.localizedDescription
            }
            busy = false
        }
    }

    private func revert() {
        do {
            try MoleUpdate.revert()
            message = "同梱版に戻しました。"
        } catch {
            message = error.localizedDescription
        }
    }
}

extension MoleUpdate {
    /// The version the app runs now, from the active engine's VERSION file.
    static var activeVersion: String { readVersion(activeRoot) ?? "0" }
}
