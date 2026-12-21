import Foundation
import Testing
@testable import Burrow

struct MoleUpdateTests {
    @Test func versionsCompareNumerically() {
        #expect(MoleUpdate.isNewer("1.10.0", than: "1.9.0"))
        #expect(MoleUpdate.isNewer("1.77.0", than: "1.74.0"))
        #expect(!MoleUpdate.isNewer("1.74.0", than: "1.74.0"))
        #expect(!MoleUpdate.isNewer("1.74.0", than: "1.77.0"))
        #expect(MoleUpdate.isNewer("2", than: "1.99.9"))
    }

    @Test func sumsFileParsesBothNameForms() {
        let text = "62f00ccbd9a70db6266657d701c98f104987e104244cf5caa4f83ff832afdd87  analyze-darwin-amd64\n"
            + "D243C4E419F390C7E5C8C0DF9C2468C8A2DCB4B063ADF97F4AAA30D755BB4A5B *status-darwin-arm64\n"
        let sums = MoleUpdate.parseSums(text)
        #expect(sums["analyze-darwin-amd64"] == "62f00ccbd9a70db6266657d701c98f104987e104244cf5caa4f83ff832afdd87")
        #expect(sums["status-darwin-arm64"] == "d243c4e419f390c7e5c8c0df9c2468c8a2dcb4b063adf97f4aaa30d755bb4a5b")
        #expect(sums.count == 2)
    }

    @Test func digestMatchesKnownVector() {
        #expect(MoleUpdate.digest(Data("abc".utf8)) == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
    }

    @Test func parserTextMustBePresent() throws {
        let root = FileManager.default.temporaryDirectory.appendingPathComponent("mole-parser-\(UUID().uuidString)")
        try FileManager.default.createDirectory(at: root, withIntermediateDirectories: true)
        defer { try? FileManager.default.removeItem(at: root) }
        let all = MoleUpdate.parserText.map { "echo \"\($0)\"" }.joined(separator: "\n")
        try all.write(to: root.appendingPathComponent("clean.sh"), atomically: true, encoding: .utf8)
        #expect(MoleUpdate.missingParserText(in: root).isEmpty)

        try "echo nothing".write(to: root.appendingPathComponent("clean.sh"), atomically: true, encoding: .utf8)
        #expect(MoleUpdate.missingParserText(in: root).count == MoleUpdate.parserText.count)
    }
}
