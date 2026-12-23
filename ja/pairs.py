# -*- coding: utf-8 -*-
"""Burrow UI strings. Key: path under Sources/Burrow. q() is a whole string literal; R() is exact source text.

Never list strings the code compares with Mole's output: Reports.swift parsing,
.when(...), selectInMenu(titled:), contains("...") and QuickReply.options.
"""


def q(en, ja):
    return ('"%s"' % en, '"%s"' % ja)


def R(en, ja):
    return (en, ja)


PLACES = "ダウンロード、デスクトップ、メール、Telegram"

T = {
"AppModel.swift": [
    R('case overview, clean, uninstall, optimize, analyze, projects, installers, slim, history, settings',
      'case overview, clean, uninstall, optimize, analyze, projects, installers, drives, systemdata, duplicates, slim, menubar, tools, history, totals, settings'),
    R('        case .slim: "Slim Apps"\n', '        case .slim: "Slim Apps"\n        case .drives: "ドライブ"\n        case .systemdata: "システムデータ"\n        case .duplicates: "重複ファイル"\n        case .menubar: "メニューバー"\n        case .tools: "ツール"\n'),
    R('        case .slim: "scissors"\n', '        case .slim: "scissors"\n        case .drives: "externaldrive"\n        case .systemdata: "internaldrive"\n        case .duplicates: "doc.on.doc"\n        case .menubar: "menubar.rectangle"\n        case .tools: "wrench.and.screwdriver"\n'),
    R('case .analyze, .projects: .blue', 'case .analyze, .projects, .drives, .systemdata, .duplicates, .menubar: .blue\n        case .tools: .violet'),
    R('        case .slim: "Drop the Intel half of universal apps"\n', '        case .slim: "Drop the Intel half of universal apps"\n        case .drives: "外付けドライブの状態と古い動画"\n        case .systemdata: "設定の「システムデータ」の内訳"\n        case .duplicates: "同じ内容のファイルを探して整理"\n        case .tools: "画面とキーボードの掃除、モニターのチェック、ファン"\n        case .menubar: "表示する値、間隔、まとめ"\n'),
    R('        case .history: "History"\n', '        case .history: "History"\n        case .totals: "累計"\n'),
    R('        case .history: "clock.arrow.circlepath"\n', '        case .history: "clock.arrow.circlepath"\n        case .totals: "chart.bar.fill"\n'),
    R('case .overview, .history: .violet', 'case .overview, .history, .totals: .violet'),
    R('        case .history: "Everything Mole changed, newest first"\n',
      '        case .history: "Everything Mole changed, newest first"\n        case .totals: "これまでに整理した容量"\n'),
    R("""            removals.start()
""", """            removals.start()
            if !Page.isHidden(.menubar), !MenuMetric.selected(UserDefaults.standard.string(forKey: MenuMetric.storageKey) ?? MenuMetric.defaultValue).isEmpty {
                status.acquire("menubar")
            }
            MenuMetric.pauseWhileScreensSleep(status)
            // After launch finishes: a status item made earlier never reaches the menu bar.
            Task {
                try? await Task.sleep(for: .seconds(1))
                MenuHider.shared.start()
            }
            Task { _ = await TotalsStore.sync() }
            Task { await DiskAlert.watch(self) }
"""),
    # Swift 6.2.3 cannot pick Task.init here, with or without translation.
    R('MainActor.assumeIsolated { Task { await self?.refreshStale() } }',
      'MainActor.assumeIsolated { _ = Task<Void, Never> { await self?.refreshStale() } }'),
    q("Overview", "概要"), q("Clean", "クリーン"), q("Uninstall", "アンインストール"), q("Optimize", "最適化"),
    q("Disk Map", "ディスクマップ"), q("Projects", "プロジェクト"), q("Installers", "インストーラ"),
    q("Slim Apps", "アプリのスリム化"), q("History", "履歴"), q("Settings", "設定"),
    q("Live health of this Mac", "この Mac の状態をリアルタイムで表示"),
    q("Caches, logs and leftovers of removed apps", "キャッシュ、ログ、削除済みアプリの残留データ"),
    q("Remove apps with everything they left behind", "アプリを残留データごと削除"),
    q("Refresh system caches and services", "システムのキャッシュとサービスを更新"),
    q("See what takes the space", "容量を使っているものを確認"),
    q("Build folders of projects you are not touching", "触っていないプロジェクトのビルドフォルダ"),
    q("Disk images and packages you no longer need", "不要になったディスクイメージとパッケージ"),
    q("Drop the Intel half of universal apps", "ユニバーサルアプリの Intel コードを削除"),
    q("Everything Mole changed, newest first", "Mole が変更した内容（新しい順）"),
    q("Protection rules, scan folders, Touch ID, deleted apps", "保護ルール、スキャン対象、Touch ID、削除済みアプリ"),
],
"BurrowApp.swift": [
    R('    @AppStorage("showInMenuBar") private var showInMenuBar = true\n\n    var body: some Scene {',
      '    @AppStorage("showInMenuBar") private var showInMenuBar = true\n\n    init() { SMC.runCommandIfAsked() }\n\n    var body: some Scene {'),
    R('NSApp.setActivationPolicy(.regular)\n        NSApp.activate()', 'DockIcon.apply()'),
    R('        .defaultSize(width: 1280, height: 820)', '        .defaultSize(width: WindowSize.saved.width, height: WindowSize.saved.height)'),
    R('                ForEach(Page.allCases) { page in\n                    Button(page.title)', '                ForEach(Page.current) { page in\n                    Button(page.title)'),
    q("Check for Updates…", "アップデートを確認…"),
    R('updater = SPUStandardUpdaterController(startingUpdater: true, updaterDelegate: nil, userDriverDelegate: nil)',
      'updater = SPUStandardUpdaterController(startingUpdater: true, updaterDelegate: nil, userDriverDelegate: nil)\n            AppUpdates.controller = updater'),
    R('Window("Burrow", id: "main")', 'Window("Burrow JA", id: "main")'),
    R('Image(nsImage: TrayIcon.image)', 'TrayLabel(monitor: model.status)'),
    q("Go", "移動"), q("Slimming apps", "アプリをスリム化しています"),
    q("Mole is still working", "Mole はまだ実行中です"),
    R(r'"“\(session.title)” has not finished. Quitting stops it where it is."', r'"「\(session.title)」は完了していません。終了すると途中で止まります。"'),
    q("Keep Working", "続ける"), q("Stop and Quit", "停止して終了"),
],
"Engine/Mole.swift": [
    q(r"Mole stopped with code \(code).", r"Mole がコード \(code) で停止しました。"),
    # proc_listchildpids returns a count, not bytes. Dividing it hid up to three children, so Stop never reached them.
    R('        let bytes = proc_listchildpids(', '        let count = proc_listchildpids('),
    R('        guard bytes > 0 else { return [] }\n        return Array(buffer.prefix(Int(bytes) / MemoryLayout<pid_t>.size))', '        guard count > 0 else { return [] }\n        return Array(buffer.prefix(Int(count)))'),
    # The engine the app runs: an updated copy from Application Support when it is newer (ja/MoleUpdate.swift).
    R('    static let root: URL = {', '    static let bundledRoot: URL = {'),
    R('    static var executable: String', '    /// The engine the app runs: the updated copy when it is newer, else the bundled one.\n    static var root: URL { MoleUpdate.activeRoot }\n\n    static var executable: String'),
    R('    // MARK: - Process bookkeeping\n', '    // MARK: - Process bookkeeping\n\n    /// True while a Mole process the app started is alive. An engine is never swapped during one.\n    static var hasRunning: Bool { liveLock.withLock { !livePIDs.isEmpty } }\n\n'),
],
"Engine/Reports.swift": [
    R(r'''"\(items.formatted()) item\(items == 1 ? "" : "s")"''', r'''"\(items.formatted()) 項目"'''),
    R(r'''" in \(cats.formatted()) categor\(cats == 1 ? "y" : "ies")"''', r'''"（\(cats.formatted()) カテゴリ）"'''),
    R(r'''"Mole could not check \(n == 1 ? "this build folder" : "\(n) build folders"), so it keeps "''', r'''"Mole が確認できなかったビルドフォルダ \(n) 件を残します"'''),
    R(r'''"\(n == 1 ? "it" : "them"): "''', r'''": "'''),
    R(r'''" and \(n - 3) more"''', r'''" ほか \(n - 3) 件"'''),
    R(r'''"Last used \(line[l])"''', r'''"最終使用: \(line[l])"'''),
    R('''["System": "Needs your password", "Review only": "Kept, check it yourself"]''', '''["System": "パスワードが必要", "Review only": "残します。各自で確認してください"]'''),
],
"Features/AnalyzePage.swift": [
    R('("Whole Mac", nil), ("Home", "~"), ("Downloads", "~/Downloads"), ("Documents", "~/Documents"),',
      '("Mac 全体", nil), ("ホーム", "~"), ("ダウンロード", "~/Downloads"), ("書類", "~/Documents"),'),
    R('("Library", "~/Library"), ("Applications", "/Applications"), ("Drives", "/Volumes"),',
      '("ライブラリ", "~/Library"), ("アプリケーション", "/Applications"), ("ドライブ", "/Volumes"),'),
    q(r"\(rest.count) more", r"ほか \(rest.count) 件"),
    q("Map another folder…", "別のフォルダをマップ…"),
    q(r"Mole is measuring \(currentName)…", r"Mole が \(currentName) を測定しています…"),
    q("Large folders take a minute ·", "大きなフォルダは時間がかかります ·"),
    q(r"Mole could not map \(currentName)", r"Mole は \(currentName) をマップできませんでした"),
    q("Try again", "再試行"),
    q("Pick a place above to map it.", "上から場所を選ぶとマップを表示します。"),
    q("This folder is empty.", "このフォルダは空です。"),
    q("Your home folder", "ホームフォルダ"),
    q("These places overlap (your Home includes your Library and Downloads), so their sizes do not add up.",
      "これらの場所は重なっています（ホームにライブラリとダウンロードを含む）。サイズの合計は一致しません。"),
    q("Worth a look", "確認をおすすめ"), q("Clean can remove", "クリーンで削除可能"),
    q("this Mac", "この Mac"), q("This Mac", "この Mac"), q("Rescan", "再スキャン"),
    q("Measure this folder again (⌘R)", "このフォルダを再測定（⌘R）"),
    q(r"\(used.bytesText) used on this Mac", r"この Mac で \(used.bytesText) を使用中"),
    q("Open", "開く"), q("Show in Finder", "Finder で表示"), q("Move to Trash…", "ゴミ箱に入れる…"),
    q(r"Move \(entry.name) to the Trash?", r"\(entry.name) をゴミ箱に入れますか？"),
    q(r"\(entry.size.bytesText) at \((entry.path as NSString).abbreviatingWithTildeInPath). You can restore it from the Trash.",
      r"\(entry.size.bytesText)、場所: \((entry.path as NSString).abbreviatingWithTildeInPath)。ゴミ箱から戻せます。"),
    q("Move to Trash", "ゴミ箱に入れる"),
    q(r"\(entry.name) could not be moved to the Trash. It may belong to macOS or another user.",
      r"\(entry.name) をゴミ箱に入れられませんでした。macOS か別のユーザーのものかもしれません。"),
],
"Features/CleanPage.swift": [
    R('confirm = .init(title: "Clean', 'let action = ConfirmAction(title: "Clean'),
    R('''                scan.start()
            }
        }
    }
}

/// "Rescan" that''', '''                scan.start()
            }
        }
        if UserDefaults.standard.bool(forKey: DiskAlert.skipCleanConfirmKey) { action.action() } else { confirm = action }
    }
}

/// "Rescan" that'''),
    R("""            if let report {
                if !report.notes.isEmpty {""", """            HeavyAppsCard()

            if let report {
                if !report.notes.isEmpty {"""),
    R("""            if let report {
                Notes(notes: report.notes.filter""", """            TrashCard(confirm: $confirm, refresh: scan.finishedAt)

            RemainingCard(confirm: $confirm, refresh: scan.finishedAt)

            RemainingCard(confirm: $confirm, refresh: scan.finishedAt, title: "システムデータの大物",
                          caption: "macOS が「システムデータ」に数える大きなフォルダのうち、Mole が消さないものです。選んだものだけ完全に削除します。チェックできない項目は、説明の方法で空けられます。",
                          load: SystemData.scan)

            ExternalCleanCard(model: model, confirm: $confirm)

            if let report {
                Notes(notes: report.notes.filter"""),
    q("Found so far", "ここまでの検出量"), q("Ready to clean", "クリーン可能"), q("Clean now", "今すぐクリーン"),
    q("Include system caches", "システムキャッシュを含める"),
    q("Mole asks for your administrator password while cleaning", "クリーン中に Mole が管理者パスワードを確認します"),
    q("Protected paths", "保護パス"), q("Nothing to clean right now.", "今クリーンするものはありません。"),
    q("The preview did not finish", "プレビューが完了しませんでした"), q("Try again", "再試行"),
    q("Mole previews everything first. Nothing is removed until you press Clean.", "Mole は最初にすべてをプレビューします。「クリーン」を押すまで何も削除しません。"),
    q("Files listed twice below are counted once.", "下で重複しているファイルは1回だけ数えます。"),
    R('report.tally.map { $0 + ". " }', 'report.tally.map { $0 + "。" }'),
    q(r"Clean \(size)?", r"\(size) をクリーンしますか？"),
    q("Mole removes the caches and logs listed here. Protected paths are skipped.", "ここに表示されたキャッシュとログを Mole が削除します。保護パスはスキップします。"),
    q(" System caches need your administrator password.", " システムキャッシュには管理者パスワードが必要です。"),
    q("Clean", "クリーン"), q("Cleaning your Mac", "Mac をクリーンしています"),
    q("Rescan", "再スキャン"), q("Stop", "停止"), q("Stop the scan (⌘R)", "スキャンを停止（⌘R）"), q("Scan again (⌘R)", "再スキャン（⌘R）"),
    q("Maintenance", "メンテナンス"), q("Mole could not finish", "Mole は完了できませんでした"),
    q("Checking…", "確認中…"), q("Not checked yet", "未確認"),
    q("step to run", "件の処理"), q("steps to run", "件の処理"),
    q("Recheck", "再確認"), q("Optimize", "最適化"), q("Optimizing", "最適化しています"),
    q("Performance diagnosis", "パフォーマンス診断"),
    q("Preview: these steps run when you press Optimize.", "プレビュー: 「最適化」を押すとこれらの処理を実行します。"),
    q("The check did not finish", "確認が完了しませんでした"),
    q("Mole is looking at your system…", "Mole がシステムを確認しています…"),
    q(r"Checking \(scan.section)", r"確認中: \(scan.section)"),
    q("Finder, DNS, Spotlight, preferences and more. Mole asks before anything needs your password.", "Finder、DNS、Spotlight、環境設定など。パスワードが必要な場合は Mole が先に確認します。"),
],
"Features/HistoryPage.swift": [
    q("Show previews and empty runs", "プレビューと空の実行を表示"), q("Reload", "再読み込み"),
    q("Open Mole's logs", "Mole のログを開く"), q("Mole could not read its history", "Mole は履歴を読めませんでした"),
    q("Try again", "再試行"), q("Reading Mole's history…", "Mole の履歴を読んでいます…"),
    q("Nothing yet.", "まだありません。"), q("No changes yet.", "まだ変更はありません。"),
    q("Runs appear here after you clean, uninstall or optimize.", "クリーン、アンインストール、最適化を実行するとここに表示されます。"),
    q(r"\(all.count) previews ran, but nothing was changed.", r"プレビューを \(all.count) 回実行しましたが、変更はありません。"),
    q("Show previews", "プレビューを表示"),
    R(r'''"\(sessions.count) run\(sessions.count == 1 ? "" : "s")"''', r'''"\(sessions.count) 回"'''),
    q(r" · \(hidden) previews hidden", r" · プレビュー \(hidden) 件を非表示"),
    q("Preview", "プレビュー"), q("Interrupted", "中断"),
    q(r"\(n) removed", r"\(n) 件削除"), q(r"\(n) to Trash", r"\(n) 件ゴミ箱へ"), q(r"\(n) skipped", r"\(n) 件スキップ"),
    q(r"\(n) failed", r"\(n) 件失敗"), q(r"\(n) rebuilt", r"\(n) 件再構築"),
    q(r"\(s.items ?? 0) items", r"\(s.items ?? 0) 項目"),
    q("Project build folders", "プロジェクトのビルドフォルダ"), q("Slim apps", "アプリのスリム化"),
],
"Features/InstallersPage.swift": [
    q("Installer files", "インストーラファイル"),
    R(r'''"\($0.count) disk image\($0.count == 1 ? "" : "s") and packages in Downloads, Desktop, Mail and Telegram."''', r'''"%s のディスクイメージとパッケージ \($0.count) 件"''' % PLACES),
    q("Looks in Downloads, Desktop, Documents, Mail and Telegram.", "ダウンロード、デスクトップ、書類、メール、Telegram を確認します。"),
    q("Looking in Downloads, Desktop, Mail and Telegram", PLACES + " を確認しています"),
    q("Rescan", "再スキャン"), q("Select none", "選択解除"), q("Select all", "すべて選択"),
    R(r'''"\(failed.count) file\(failed.count == 1 ? "" : "s") could not be moved to the Trash: "''', r'''"\(failed.count) 件のファイルをゴミ箱に入れられませんでした: "'''),
    q("No installer files left behind.", "残っているインストーラファイルはありません。"),
    q("Show in Finder", "Finder で表示"),
    R(r'''"\(selected.count) file\(selected.count == 1 ? "" : "s") · \(selectedBytes.bytesText)"''', r'''"\(selected.count) 件 · \(selectedBytes.bytesText)"'''),
    q("They go to the Trash, so you can put them back.", "ゴミ箱に移動するので、元に戻せます。"),
    q("Move to Trash", "ゴミ箱に入れる"),
    R(r'''"Move \(selected.count) installer\(selected.count == 1 ? "" : "s") to the Trash?"''', r'''"インストーラ \(selected.count) 件をゴミ箱に入れますか？"'''),
    q(r"\(selectedBytes.bytesText). You can restore them from the Trash.", r"\(selectedBytes.bytesText)。ゴミ箱から戻せます。"),
],
"Features/Leftovers.swift": [
    R('case cache = "Cache", logs = "Logs", state = "Window state", web = "Web data", data = "App data", settings = "Settings"',
      'case cache = "キャッシュ", logs = "ログ", state = "ウインドウの状態", web = "Web データ", data = "アプリのデータ", settings = "設定"'),
    q("Leftovers of removed apps", "削除済みアプリの残留データ"),
    R(r'''"\($0.count) app\($0.count == 1 ? " that is" : "s that are") gone left files behind. "''', r'''"削除済みのアプリ \($0.count) 個がファイルを残しています。"'''),
    q("Caches, logs and web data unused for a week; settings and data too while the app is in the Trash or was just deleted. Everything goes to the Trash.",
      "1週間使われていないキャッシュ、ログ、Web データが対象です。アプリがゴミ箱にある場合や削除直後は、設定とデータも含みます。すべてゴミ箱に移動します。"),
    q("Looking through your Library", "ライブラリを確認しています"), q("Rescan", "再スキャン"),
    q("Select none", "選択解除"), q("Select all", "すべて選択"),
    R(r'''"\(failed.count) item\(failed.count == 1 ? "" : "s") could not be moved to the Trash."''', r'''"\(failed.count) 項目をゴミ箱に入れられませんでした。"'''),
    q("No leftovers of removed apps.", "削除済みアプリの残留データはありません。"),
    R(r'"Changed \(left.lastUsed', r'"変更 \(left.lastUsed'),
    R(r'"Show \(item.kind.rawValue.lowercased()) in Finder"', r'"\(item.kind.rawValue) を Finder で表示"'),
    R(r'''"\(chosen.count) app\(chosen.count == 1 ? "" : "s") · \(chosen.map(\.bytes).reduce(0, +).bytesText)"''', r'''"\(chosen.count) 個のアプリ · \(chosen.map(\.bytes).reduce(0, +).bytesText)"'''),
    q("Their leftovers go to the Trash, so you can put them back.", "残留データはゴミ箱に移動するので、元に戻せます。"),
    q("Move to Trash", "ゴミ箱に入れる"),
    R(r'''"Move what \(chosen.count) removed app\(chosen.count == 1 ? "" : "s") left to the Trash?"''', r'''"削除済みアプリ \(chosen.count) 個の残留データをゴミ箱に入れますか？"'''),
    R(r'''"\(items) item\(items == 1 ? "" : "s"), \(chosen.map(\.bytes).reduce(0, +).bytesText). You can restore them from the Trash."''', r'''"\(items) 項目、\(chosen.map(\.bytes).reduce(0, +).bytesText)。ゴミ箱から戻せます。"'''),
],
"Features/OverviewPage.swift": [
    R('HStack { Text("Battery").cardTitle(); Spacer(); if let st = b?.status { Tag(text: st) } }', 'HStack { Text("Battery").cardTitle().layoutPriority(1).lineLimit(1); Spacer(); if let st = b?.status { Tag(text: st).fixedSize() } }'),
    R('"--interval", "2s"', '"--interval", MenuMetric.intervalArgument'),
    R('    func release(_ owner: String) {\n', '    var isRunning: Bool { task != nil }\n    func pause() { stop() }\n    func resume() { if !owners.isEmpty { start() } }\n\n    func release(_ owner: String) {\n'),
    R('    @Published var pressure: MemoryPressure?\n', '    @Published var pressure: MemoryPressure?\n    @Published var power: PowerMeter.Reading?\n    private let powerMeter = PowerMeter()\n'),
    R('        pressure = MemoryPressure.now\n', '        pressure = MemoryPressure.now\n        power = powerMeter.read()\n'),
    q("Normal", "正常"), q("High", "高"), q("Critical", "危険"),
    q("Caches and logs", "キャッシュとログ"), q("Project build folders", "プロジェクトのビルドフォルダ"),
    q("Live status stopped", "ライブ表示が停止しました"), q("Restart", "再開"), q("Free space", "空き容量"),
    q(r"\(p.bytesText) purgeable", r"\(p.bytesText) 解放可能"), q(" free", " 空き"),
    R(r'''?? "–") used")''', r'''?? "–") 使用中")'''), R(r'''?? "–") total")''', r'''?? "–") 合計")'''),
    q("Health score", "健康スコア"),
    R(r'"Health score \(score) of 100, ', r'"健康スコア \(score)/100、'),
    q("Memory", "メモリ"), q("Battery", "バッテリー"), q("Network", "ネットワーク"),
    R(r'''"Load \(String(format: "%.2f", s?.cpu?.load1 ?? 0)) · \(s?.procs ?? 0) procs"''', r'''"負荷 \(String(format: "%.2f", s?.cpu?.load1 ?? 0)) · \(s?.procs ?? 0) プロセス"'''),
    q(r"Pressure \(p.label.lowercased())", r"メモリ圧迫: \(p.label)"),
    R(r'''?? "–") of \(m?.total.bytesText''', r'''?? "–") / \(m?.total.bytesText'''),
    q(r"\($0) cycles", r"充放電 \($0) 回"), q("No battery, on power", "バッテリーなし（電源接続）"),
    q("Drawing %.1f W", "消費 %.1f W"), q("MB/s in", "MB/s 受信"), q("%.2f MB/s out", "%.2f MB/s 送信"),
    q("Busiest processes", "負荷の高いプロセス"), q(r"Up \($0)", r"稼働 \($0)"),
    q("Scanning…", "スキャン中…"), q("Check now", "今すぐ確認"), q("Try again", "再試行"),
    q("Found so far", "ここまでの検出量"),
    q(r"Checked \(at.formatted(.relative(presentation: .named)))", r"確認: \(at.formatted(.relative(presentation: .named)))"),
    q("Scan to see what Mole can free", "スキャンして解放できる容量を確認"),
    q("The last scan did not finish", "前回のスキャンは完了しませんでした"),
    q("Old installers", "古いインストーラ"), q("Looking…", "確認中…"),
    R(r'''"\(files.count) file\(files.count == 1 ? "" : "s") in Downloads and more"''', r'''"ダウンロードなどに \(files.count) 件"'''),
],
"Features/ProjectsPage.swift": [
    q("Scanning", "スキャン中"), q("Found so far", "ここまでの検出量"), q("Build folders found", "見つかったビルドフォルダ"),
    q("node_modules, .next, dist, target, .venv and other folders a reinstall or build brings back.", "node_modules、.next、dist、target、.venv など、再インストールやビルドで戻せるフォルダです。"),
    q("Moving folders to the Trash…", "フォルダをゴミ箱に移動しています…"),
    q(r"Looking in \(scan.status)", r"確認中: \(scan.status)"), q("Scan folders", "スキャン対象"), q("Change scan folders", "スキャン対象を変更"),
    q("Your whole home folder is a scan folder; it is too large to finish", "ホームフォルダ全体がスキャン対象です。大きすぎて完了できません"),
    R(r'''"\(failed.count) folder\(failed.count == 1 ? "" : "s") could not be moved to the Trash"''', r'''"\(failed.count) 個のフォルダをゴミ箱に入れられませんでした"'''),
    q(r"\(groups.count) projects · \(report.artifacts.count) folders", r"\(groups.count) プロジェクト · \(report.artifacts.count) フォルダ"),
    q("Select none", "選択解除"), q("Select all", "すべて選択"),
    q("No build folders in your scan folders.", "スキャン対象にビルドフォルダはありません。"),
    q("Projects looks in the folders listed in Settings.", "「設定」に登録したフォルダを確認します。"),
    q("The scan did not finish", "スキャンが完了しませんでした"), q("Try again", "再試行"),
    R(r'''"\(selected.count) folder\(selected.count == 1 ? "" : "s") · \(selectedBytes.bytesText)"''', r'''"\(selected.count) 個 · \(selectedBytes.bytesText)"'''),
    q("Mole removes them; a reinstall or build brings them back.", "Mole が削除します。再インストールやビルドで戻せます。"),
    q("They go to the Trash; a reinstall or build brings them back.", "ゴミ箱に移動します。再インストールやビルドで戻せます。"),
    q("Remove selected", "選択項目を削除"),
    q("Collapse", "折りたたむ"), q("Expand", "展開"), q("Show in Finder", "Finder で表示"),
    q(r"Remove all \(selected.count) build folders?", r"ビルドフォルダ \(selected.count) 個をすべて削除しますか？"),
    q(r"\(selectedBytes.bytesText). Mole deletes them with its own safety checks and shows its final count before it starts.", r"\(selectedBytes.bytesText)。Mole が安全確認をしながら削除し、開始前に最終的な件数を表示します。"),
    q("Continue", "続行"), q("Removing build folders", "ビルドフォルダを削除しています"),
    R(r'''"Move \(selected.count) build folder\(selected.count == 1 ? "" : "s") to the Trash?"''', r'''"ビルドフォルダ \(selected.count) 個をゴミ箱に入れますか？"'''),
    q(r"\(selectedBytes.bytesText). You can restore them from the Trash; a reinstall or build also recreates them.", r"\(selectedBytes.bytesText)。ゴミ箱から戻せます。再インストールやビルドでも再作成できます。"),
    q("Move to Trash", "ゴミ箱に入れる"),
],
"Features/RemovalWatcher.swift": [
    q(r"\(name(0)) was removed", r"\(name(0)) を削除しました"), q(r"\(leftovers.count) apps were removed", r"\(leftovers.count) 個のアプリを削除しました"),
    q(r"It left \(bytes.bytesText) behind: \(kinds).", r"\(bytes.bytesText) が残っています: \(kinds)。"),
    R(r'''"\(failed) item\(failed == 1 ? "" : "s") could not be moved. Open Burrow to see them."''', r'''"\(failed) 項目を移動できませんでした。Burrow を開いて確認してください。"'''),
    q("Nothing was moved: the app is back, or its files are in use again.", "移動しませんでした。アプリが戻されたか、ファイルが使用中です。"),
    q(r"Moved \(moved.bytesText) to the Trash. You can put it back from there.", r"\(moved.bytesText) をゴミ箱に移動しました。ゴミ箱から戻せます。"),
    q("Move to Trash", "ゴミ箱に入れる"), q("Not now", "今はしない"), q("Close", "閉じる"),
],
"Features/RunSheet.swift": [
    R('Button(option.label)', 'Button(JA.t(option.label))'),
    R('Button("Continue", action: sendPassword)', 'Button("続行", action: sendPassword)'),
    q("Hide log", "ログを隠す"), q("Show log", "ログを表示"), q("Mole's own output, line by line", "Mole の出力をそのまま表示"),
    q("Done", "完了"), q("Stop", "停止"), q("Stops Mole the way Ctrl-C would, so Mole cleans up after itself", "Ctrl-C と同じ方法で Mole を止め、後片付けまで任せます"),
    q("Starting Mole…", "Mole を起動しています…"),
    q("Mole needs your administrator password for this step", "この処理には管理者パスワードが必要です"),
    q("Password", "パスワード"), q("The password goes straight to macOS sudo and is never stored.", "パスワードは macOS の sudo に直接渡し、保存しません。"),
    q("Working…", "実行中…"), q("Waiting for your password", "パスワードを待っています"), q("Waiting for you", "確認を待っています"),
    q("Finished", "完了"), q("Stopped", "停止しました"), q(r"Mole stopped with code \(code)", r"Mole がコード \(code) で停止しました"),
    q("Would free", "解放予定"), q("Nothing removed", "削除なし"), q("To free", "解放予定"), q("Freed", "解放済み"), q("Freed so far", "ここまでの解放量"),
    q("Starting Mole", "Mole を起動しています"), q("Working", "実行中"), q("Waiting for your answer", "回答を待っています"),
    q(r"Working on \($0.lowercased())", r"実行中: \($0)"),
    q("Check what Mole will remove, then confirm", "Mole が削除する内容を確認してください"),
    q("Preview only · nothing was removed", "プレビューのみ · 何も削除していません"), q("Nothing was changed", "変更はありません"),
    q(r"Freed \(progress.freed.bytesText) · \(count(done.count))", r"\(progress.freed.bytesText) を解放 · \(count(done.count))"),
    q(r"\(count(done.count)) done", r"\(count(done.count)) 完了"), q("Mole stopped early", "Mole が途中で停止しました"),
    R(r'''"\(n) \(progress.planned.isEmpty ? "step" : "app")\(n == 1 ? "" : "s")"''', r'''"\(n) \(progress.planned.isEmpty ? "ステップ" : "アプリ")"'''),
    q("Steps done", "完了したステップ"), q("Item", "項目"), q("Kept", "残しました"),
    q("Will be removed", "削除予定"), q("In progress", "実行中"), q("Waiting", "待機中"), q("Failed", "失敗"),
],
"Features/SettingsPage.swift": [
    R('VStack(alignment: .leading, spacing: 18) {\n            HStack(alignment: .top, spacing: 18) {\n                PathListCard(', 'VStack(alignment: .leading, spacing: 18) {\n            MaxCleanCard(entries: $whitelist)\n\n            HStack(alignment: .top, spacing: 18) {\n                PathListCard('),
    R('GlowCard(glow: .ember, style: .rim, padding: 22) {', 'WindowSizeCard()\n\n            UpdatesCard()\n\n            MoleUpdateCard()\n\n            AlertsCard()\n\n            ContentCard()\n\n            ExperimentalCard()\n\n            GlowCard(glow: .ember, style: .rim, padding: 22) {'),
    q("Protected paths", "保護パス"), q("Clean, Optimize and Slim never touch these. Wildcards like * work.", "クリーン、最適化、スリム化はここを変更しません。* などのワイルドカードも使えます。"),
    q("Project scan folders", "プロジェクトのスキャン対象"), q("Where Projects looks for build folders.", "ビルドフォルダを探す場所です。"),
    q("Your whole home folder is slow to scan and can time out. Project folders work best.", "ホームフォルダ全体は時間がかかり、タイムアウトすることがあります。プロジェクトフォルダの指定をおすすめします。"),
    q("Touch ID for admin steps", "管理者操作の Touch ID"), q("On", "オン"), q("Off", "オフ"),
    q("Approve Mole's administrator steps with your fingerprint instead of typing the password. Changing it asks for your password once.", "Mole の管理者操作を、パスワードの代わりに指紋で承認します。変更時に一度パスワードを確認します。"),
    q("Turn off", "オフにする"), q("Turn on", "オンにする"), q("Touch ID for sudo", "sudo の Touch ID 設定"),
    q("About", "このアプリについて"),
    q(r"A free, open-source window for Mole \(Mole.version), the macOS cleaner by tw93. Clean, Uninstall, Optimize, Slim and removing all build folders run through Mole and its safety checks; installers, single build folders and Disk Map items you pick go to the Trash.",
      r"tw93 の macOS クリーナー Mole \(Mole.version) を操作する、無料のオープンソースアプリです。クリーン、アンインストール、最適化、スリム化、ビルドフォルダの一括削除は Mole の安全確認を通ります。インストーラ、個別のビルドフォルダ、ディスクマップで選んだ項目はゴミ箱に移動します。"),
    q("Licensed GPL-3.0, like Mole.", "Mole と同じく GPL-3.0 です。"), q("Mole on GitHub", "GitHub の Mole"), q("Mole's logs", "Mole のログ"),
    q("When you delete an app", "アプリを削除したとき"),
    q("Burrow spots the files a deleted app leaves behind and offers to move them to the Trash. To notice in time, it keeps running after you close its window.", "Burrow は削除したアプリの残留ファイルを見つけ、ゴミ箱への移動を提案します。すぐ気づけるよう、ウインドウを閉じても動作を続けます。"),
    q("Offer to clean up", "片付けを提案する"), q("Show in menu bar", "メニューバーに表示"), q("Start Burrow at login", "ログイン時に Burrow を起動"),
    q("Add a path", "パスを追加"), q("Choose a folder", "フォルダを選択"), q("None yet", "まだありません"), q("Remove", "削除"), q(r"Remove \(entry)", r"\(entry) を削除"),
],
"Features/Shared.swift": [
    R('case .info: Tag(text: "Manual"', 'case .info:\n                ManualGuideButton(name: item.name)\n                Tag(text: "Manual"'),
    q("Checked just now", "たった今確認"),
    q(r"Checked \(date.formatted(.relative(presentation: .named)))", r"確認: \(date.formatted(.relative(presentation: .named)))"),
    q("Mole could not finish", "Mole は完了できませんでした"), q("Looking…", "確認中…"), q("Not scanned yet", "未スキャン"),
    q("Mole is starting…", "Mole を起動しています…"), q("Scanning", "スキャン中"), q("Manual", "手動"),
    q("Mole lists this but leaves it to you", "Mole は表示だけ行い、操作は任せます"), q("Open Settings", "設定を開く"),
    q("Privacy & Security → Full Disk Access: turn on Burrow, then scan again", "プライバシーとセキュリティ → フルディスクアクセスで Burrow をオンにして、再スキャンしてください"),
    q("Skipped", "スキップ"), q("Clear selection (Esc)", "選択解除（Esc）"), q("Clear selection", "選択解除"), q("Cancel", "キャンセル"),
],
"Features/SlimPage.swift": [
    q("Intel code in universal apps", "ユニバーサルアプリの Intel コード"),
    q("Each app is slimmed on a copy that must pass code signing and Gatekeeper first. App updates bring the Intel code back.", "各アプリはコピー上でスリム化し、コード署名と Gatekeeper の確認を通します。アプリを更新すると Intel コードは戻ります。"),
    q("Reading the architecture of every app", "各アプリのアーキテクチャを確認しています"),
    q("Select none", "選択解除"), q("Select all", "すべて選択"), q("Every app is already Apple-silicon only.", "すべてのアプリが Apple シリコン専用です。"),
    q(r"\(app.bytes.bytesText) of Intel code", r"Intel コード \(app.bytes.bytesText)"),
    q("Running apps are skipped, so quit them first. Mole shows the final list and waits for your confirmation.", "実行中のアプリはスキップするので、先に終了してください。Mole が最終リストを表示し、確認を待ちます。"),
    q("The scan did not finish", "スキャンが完了しませんでした"), q("Try again", "再試行"),
    R(r'''"\(selected.count) app\(selected.count == 1 ? "" : "s") · \(selectedBytes.bytesText)"''', r'''"\(selected.count) 個のアプリ · \(selectedBytes.bytesText)"'''),
    q("Originals go to the Trash after the slim copy passes its checks.", "スリム化したコピーが確認を通ると、元のアプリはゴミ箱に移動します。"),
    q("Slim apps", "スリム化する"), q("Slimming apps", "アプリをスリム化しています"),
],
"Features/Tray.swift": [
    # .preferredColorScheme does not reach a menu bar window, so light mode left text black on the dark card.
    R('        .preferredColorScheme(.dark)\n        .onAppear { monitor.acquire("tray") }',
      '        .environment(\\.colorScheme, .dark)\n        .foregroundStyle(.white)\n        .preferredColorScheme(.dark)\n        .onAppear { monitor.acquire("tray") }'),
    R('                    Button("Settings…") { open(.settings) }\n', '                    Button("アップデートを確認…") { AppUpdates.check() }\n                    Button("Settings…") { open(.settings) }\n'),
    R("""            HStack(spacing: 10) {
                vital("CPU",""", """            PowerRow(monitor: monitor)

            HStack(spacing: 10) {
                vital("CPU","""),
    R('Text("Burrow").font(.system(size: 14', 'Text("Burrow JA").font(.system(size: 14'),
    q(r"Health \(score)", r"健康 \(score)"), q("Opens Disk Map", "ディスクマップを開く"), q("Memory", "メモリ"), q("Battery", "バッテリー"), q("Network", "ネットワーク"),
    q("Caches and logs", "キャッシュとログ"), q("Leftovers of removed apps", "削除済みアプリの残留データ"), q("Old installers", "古いインストーラ"),
    q("Looking…", "確認中…"), q("Not checked", "未確認"), q("Open Burrow", "Burrow を開く"), q("Settings…", "設定…"), q("Quit Burrow", "Burrow を終了"),
    q("More", "その他"), q("Free space", "空き容量"), q(" free", " 空き"),
    q(r"\($0.used.bytesText) used of \($0.total.bytesText)", r"\($0.total.bytesText) 中 \($0.used.bytesText) 使用"), q("Reading the disk…", "ディスクを読み取っています…"),
    q(r"Memory pressure \($0.label)", r"メモリ圧迫 \($0.label)"), q("Opens Overview", "概要を開く"),
    q("Scanning…", "スキャン中…"), q("Not scanned", "未スキャン"), q("None", "なし"),
    q("Clean", "クリーン"), q(r"Clean \(title.lowercased()), \(value)", r"\(title) をクリーン、\(value)"), q("Asks before Mole cleans", "Mole がクリーン前に確認します"),
],
"Features/UninstallPage.swift": [
    q("Apps", "アプリ"), q("Leftovers", "残留データ"), q("Search apps", "アプリを検索"), q(r"Search \(catalog.apps.count) apps", r"\(catalog.apps.count) 個のアプリを検索"),
    q("Largest", "サイズ順"), q("Reload the app list", "アプリ一覧を再読み込み"), q("Search", "検索"),
    q("Mole could not list your apps", "Mole はアプリ一覧を取得できませんでした"), q("Try again", "再試行"), q("No apps found.", "アプリが見つかりません。"),
    q(r"No app matches “\(query)”.", r"「\(query)」に一致するアプリはありません。"), q("Clear search", "検索をクリア"),
    q("Sizes are the app bundles as Mole measured them. Leftovers are listed in the preview.", "サイズは Mole が測定したアプリ本体の大きさです。残留データはプレビューに表示します。"),
    q("Finding your apps", "アプリを探しています"), q(r"\(chosen.count) selected · \(chosenBytes.bytesText)", r"\(chosen.count) 個選択 · \(chosenBytes.bytesText)"),
    q("Personal data too", "個人データも削除"), q("Also remove the app's documents and settings Mole finds", "Mole が見つけたアプリの書類と設定も削除します"),
    q("Skip Trash", "ゴミ箱を使わない"), q("Delete for good instead of moving to the Trash", "ゴミ箱に移動せず完全に削除します"),
    q("Preview", "プレビュー"), q("Preview uninstall", "アンインストールをプレビュー"), q("See every file Mole would remove, without removing anything", "何も削除せず、Mole が削除するファイルをすべて確認します"),
    q("Uninstall", "アンインストール"), R(r'''"Uninstall \(chosen.count) app\(chosen.count == 1 ? "" : "s")?"''', r'''"\(chosen.count) 個のアプリをアンインストールしますか？"'''),
    q("Apps and their leftovers are deleted for good. Mole shows the full list and asks once more.", "アプリと残留データを完全に削除します。Mole が全リストを表示し、もう一度確認します。"),
    q("Apps and their leftovers go to the Trash, so you can still restore them. Mole shows the full list and asks once more.", "アプリと残留データはゴミ箱に移動するので、元に戻せます。Mole が全リストを表示し、もう一度確認します。"),
    q("Uninstalling", "アンインストールしています"), q("Size unknown", "サイズ不明"), q("Show in Finder", "Finder で表示"), q("Search (⌘F)", "検索（⌘F）"),
],
"RootView.swift": [
    R('            ForEach(Page.allCases) { page in\n                if page == .history', '            ForEach(Page.sidebar(order: pageOrder, hidden: hiddenPages)) { page in\n                if page == .history'),
    R('struct Sidebar: View {\n', 'struct Sidebar: View {\n    @AppStorage(Page.orderKey) private var pageOrder = ""\n    @AppStorage(Page.hiddenKey) private var hiddenPages = ""\n'),
    R('        case .history: HistoryPage()\n', '        case .drives: DrivesPage()\n        case .systemdata: SystemDataPage()\n        case .duplicates: DuplicatesPage()\n        case .menubar: MenuBarPage()\n        case .tools: ToolsPage()\n        case .history: HistoryPage()\n        case .totals: TotalsPage()\n'),
    # "アンインストール" wraps once the row shows its status dot.
    R('Text(page.title).font(.system(size: 14', 'Text(page.title).lineLimit(1).fixedSize().font(.system(size: 14'),
    R('Text("Burrow").font(.system(size: 17', 'Text("Burrow JA").font(.system(size: 17'),
    q(r"Engine: Mole \(Mole.version)", r"Mole \(Mole.version)\nBurrow \(AppUpdates.baseVersion)\nBurrow JA \(AppUpdates.version)"), q("Scanning", "スキャン中"),
],
}

# Test expectations for text translated in Reports.swift.
TESTS = [
    R('hasSuffix("~/PROJECTS/c/dist and 1 more")', 'hasSuffix("~/PROJECTS/c/dist ほか 1 件")'),
    R('"Last used 2d ago"', '"最終使用: 2d ago"'),
    R('"Needs your password · /Library/LaunchDaemons"', '"パスワードが必要 · /Library/LaunchDaemons"'),
]

# Must survive apply: the code matches these against Mole's English output.
KEEP = {
    "Engine/Reports.swift": ['"Potential space:"', '"Would remove"', '"Files to be removed:"', '"Dry run complete"'],
    "Features/CleanPage.swift": ['"System caches need sudo"', '"Would apply"'],
    "Features/ProjectsPage.swift": ['"Select Artifacts to Purge"'],
    "Features/SlimPage.swift": ['"Select apps to slim"'],
    "Features/RunSheet.swift": ['["Remove", "Uninstall", "Slim", "Clean", "Delete", "Purge", "Optimize"]'],
    "Engine/Mole.swift": ['"en_US.UTF-8"'],
}
