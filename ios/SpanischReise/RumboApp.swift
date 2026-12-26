import SwiftUI
import WebKit
import AVFoundation
import Speech

@main struct RumboApp: App {
    var body: some Scene { WindowGroup { RumboView().ignoresSafeArea(.container, edges: .bottom) } }
}
struct RumboView: UIViewRepresentable {
    func makeCoordinator() -> Bridge { Bridge() }
    func makeUIView(context: Context) -> WKWebView {
        let c = WKWebViewConfiguration()
        let bridge = context.coordinator
        c.userContentController.add(WeakHandler(bridge), name: "rumbo")
        if let stored = UserDefaults.standard.string(forKey: "rumbo.state"),
           let encoded = try? JSONSerialization.data(withJSONObject: [stored]),
           let json = String(data: encoded, encoding: .utf8) {
            c.userContentController.addUserScript(WKUserScript(source: "window.__nativeState=(\(json))[0];", injectionTime: .atDocumentStart, forMainFrameOnly: true))
        }
        let web = WKWebView(frame: .zero, configuration: c)
        bridge.web = web
        web.uiDelegate = bridge
        web.navigationDelegate = bridge
        web.scrollView.contentInsetAdjustmentBehavior = .never
        web.isOpaque = false
        web.backgroundColor = .systemBackground
        if let url = Bundle.main.url(forResource: "rumbo", withExtension: "html") {
            web.loadFileURL(url, allowingReadAccessTo: url.deletingLastPathComponent())
        }
        return web
    }
    func updateUIView(_ uiView: WKWebView, context: Context) {}
    static func dismantleUIView(_ uiView: WKWebView, coordinator: Bridge) {
        coordinator.stopListening(cancel: true)
        uiView.configuration.userContentController.removeScriptMessageHandler(forName: "rumbo")
    }
}
final class WeakHandler: NSObject, WKScriptMessageHandler {
    weak var target: Bridge?
    init(_ target: Bridge) { self.target = target }
    func userContentController(_ userContentController: WKUserContentController, didReceive message: WKScriptMessage) {
        target?.userContentController(userContentController, didReceive: message)
    }
}
final class Bridge: NSObject, WKScriptMessageHandler, WKUIDelegate, WKNavigationDelegate {
    weak var web: WKWebView?
    private let synthesizer = AVSpeechSynthesizer()
    private let engine = AVAudioEngine()
    private let recognizer = SFSpeechRecognizer(locale: Locale(identifier: "es-MX"))
    private var request: SFSpeechAudioBufferRecognitionRequest?
    private var task: SFSpeechRecognitionTask?
    private var tapped = false
    private var generation = UUID()
    private var timeout: DispatchWorkItem?
    private var lastText = ""
    func userContentController(_ userContentController: WKUserContentController, didReceive message: WKScriptMessage) {
        guard message.frameInfo.isMainFrame, let body = message.body as? [String: Any], let action = body["action"] as? String else { return }
        switch action {
        case "save": if let value = body["value"] as? String { UserDefaults.standard.set(value, forKey: "rumbo.state") }
        case "speak": if let text = body["text"] as? String { speak(text, slow: body["slow"] as? Bool ?? false) }
        case "listen": authorizeListening()
        case "stopListen": stopListening(cancel: true)
        case "export": if let value = body["value"] as? String { export(value) }
        default: break
        }
    }
    private func speak(_ text: String, slow: Bool) {
        stopListening(cancel: true)
        synthesizer.stopSpeaking(at: .immediate)
        let session = AVAudioSession.sharedInstance()
        try? session.setCategory(.playback, mode: .spokenAudio)
        try? session.setActive(true)
        let voices = AVSpeechSynthesisVoice.speechVoices()
        guard let voice = voices.first(where: { $0.language == "es-MX" }) ?? voices.first(where: { $0.language.hasPrefix("es-") }) else {
            notice("Keine spanische Stimme verfügbar. Bitte eine spanische Systemstimme installieren."); return
        }
        let u = AVSpeechUtterance(string: text)
        u.voice = voice; u.rate = AVSpeechUtteranceDefaultSpeechRate * (slow ? 0.72 : 0.95)
        synthesizer.speak(u)
    }
    private func authorizeListening() {
        guard let recognizer, recognizer.supportsOnDeviceRecognition else { notice("Lokale Spracherkennung für es-MX ist auf diesem Gerät nicht verfügbar. Bitte tippen."); return }
        stopListening(cancel: true)
        let authToken = generation
        SFSpeechRecognizer.requestAuthorization { [weak self] status in
            DispatchQueue.main.async {
                guard let self, self.generation == authToken else { return }
                guard status == .authorized else { self.notice("Spracherkennung nicht freigegeben. Bitte tippen."); return }
                AVAudioSession.sharedInstance().requestRecordPermission { granted in
                    DispatchQueue.main.async {
                        guard self.generation == authToken else { return }
                        if granted { self.startListening() } else { self.notice("Mikrofon nicht freigegeben. Bitte tippen.") }
                    }
                }
            }
        }
    }
    private func startListening() {
        guard let recognizer, recognizer.supportsOnDeviceRecognition, recognizer.isAvailable else { notice("Lokale Spracherkennung derzeit nicht verfügbar."); return }
        stopListening(cancel: true)
        synthesizer.stopSpeaking(at: .immediate)
        let token = generation
        let session = AVAudioSession.sharedInstance()
        do {
            try session.setCategory(.record, mode: .measurement, options: [])
            try session.setActive(true)
            let req = SFSpeechAudioBufferRecognitionRequest()
            req.requiresOnDeviceRecognition = true
            req.shouldReportPartialResults = true
            request = req; lastText = ""
            let input = engine.inputNode
            let format = input.outputFormat(forBus: 0)
            guard format.sampleRate > 0, format.channelCount > 0 else { throw NSError(domain: "Rumbo", code: 1) }
            input.installTap(onBus: 0, bufferSize: 1024, format: format) { buffer, _ in req.append(buffer) }
            tapped = true
            engine.prepare(); try engine.start()
            task = recognizer.recognitionTask(with: req) { [weak self] result, error in
                DispatchQueue.main.async {
                    guard let self, self.generation == token else { return }
                    if let result { self.lastText = result.bestTranscription.formattedString; self.sendText(self.lastText, finished: result.isFinal) }
                    if error != nil || result?.isFinal == true {
                        if self.lastText.isEmpty { self.notice("Keine Sprache erkannt. Bitte erneut versuchen oder tippen.") }
                        else { self.sendText(self.lastText, finished: true) }
                        self.stopListening(cancel: true)
                    }
                }
            }
            notice("Hört zu … (max. 20 Sekunden)")
            let work = DispatchWorkItem { [weak self] in
                guard let self, self.generation == token else { return }
                if !self.lastText.isEmpty { self.sendText(self.lastText, finished: true) } else { self.notice("Zeit abgelaufen. Bitte erneut versuchen.") }
                self.stopListening(cancel: true)
            }
            timeout = work; DispatchQueue.main.asyncAfter(deadline: .now()+20, execute: work)
        } catch { stopListening(cancel: true); notice("Mikrofon konnte nicht gestartet werden. Bitte tippen.") }
    }
    func stopListening(cancel: Bool) {
        let wasRecording = tapped || engine.isRunning
        generation = UUID(); timeout?.cancel(); timeout = nil
        if engine.isRunning { engine.stop() }
        if tapped { engine.inputNode.removeTap(onBus: 0); tapped = false }
        request?.endAudio()
        if cancel { task?.cancel() }
        task = nil; request = nil
        if wasRecording { try? AVAudioSession.sharedInstance().setActive(false, options: .notifyOthersOnDeactivation) }
    }
    private func call(_ function: String, _ args: [Any]) {
        guard let data = try? JSONSerialization.data(withJSONObject: args), let json = String(data: data, encoding: .utf8) else { return }
        web?.evaluateJavaScript("window.\(function)?.apply(null, \(json))", completionHandler: nil)
    }
    private func notice(_ text: String) { call("rumboNotice", [text]) }
    private func sendText(_ text: String, finished: Bool) { call("rumboSpeech", [text, finished]) }
    private func presenter() -> UIViewController? {
        var p = web?.window?.rootViewController
        while let next = p?.presentedViewController { p = next }
        return p
    }
    private func export(_ value: String) {
        let url = FileManager.default.temporaryDirectory.appendingPathComponent("rumbo-lernstand.json")
        do { try value.write(to: url, atomically: true, encoding: .utf8) } catch { notice("Export fehlgeschlagen."); return }
        let share = UIActivityViewController(activityItems: [url], applicationActivities: nil)
        share.popoverPresentationController?.sourceView = web
        share.popoverPresentationController?.sourceRect = web?.bounds ?? .zero
        presenter()?.present(share, animated: true)
    }
    func webView(_ webView: WKWebView, decidePolicyFor navigationAction: WKNavigationAction, decisionHandler: @escaping (WKNavigationActionPolicy) -> Void) {
        decisionHandler(navigationAction.request.url?.isFileURL == true ? .allow : .cancel)
    }
    func webView(_ webView: WKWebView, runJavaScriptAlertPanelWithMessage message: String, initiatedByFrame frame: WKFrameInfo, completionHandler: @escaping () -> Void) {
        guard let p = presenter() else { completionHandler(); return }
        let a = UIAlertController(title: "Rumbo", message: message, preferredStyle: .alert)
        a.addAction(UIAlertAction(title: "OK", style: .default) { _ in completionHandler() }); p.present(a, animated: true)
    }
    func webView(_ webView: WKWebView, runJavaScriptConfirmPanelWithMessage message: String, initiatedByFrame frame: WKFrameInfo, completionHandler: @escaping (Bool) -> Void) {
        guard let p = presenter() else { completionHandler(false); return }
        let a = UIAlertController(title: "Rumbo", message: message, preferredStyle: .alert)
        a.addAction(UIAlertAction(title: "Abbrechen", style: .cancel) { _ in completionHandler(false) })
        a.addAction(UIAlertAction(title: "OK", style: .default) { _ in completionHandler(true) }); p.present(a, animated: true)
    }
}
