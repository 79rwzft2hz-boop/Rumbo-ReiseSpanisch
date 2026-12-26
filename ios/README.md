# Rumbo – Reise-Spanisch 1.1

Deutsch / lateinamerikanisches Spanisch, A1/A2-orientiert. 361 Wörter und Wendungen in 12 Themen, 18 Rollenspiele mit je 4 Gesprächsschritten, 12 Grammatiklektionen mit insgesamt 36 Lückensätzen, 28 Tages-Einheiten, 20-Aufgaben-Einstiegscheck, aktiver Wortabruf, Karteikarten, Zuordnung, Hörtraining, Satzbau, Wörterbuch und Fortschrittsübersicht. Das Reisedatum ist auf 25.01.2027 voreingestellt und frei änderbar.

## iPhone / iPad (iOS 16 oder neuer)
1. ZIP auf dem Mac entpacken. `SpanischReise.xcodeproj` in Xcode öffnen.
2. In Xcode unter Settings > Accounts mit dem Apple Account anmelden. Im Target Rumbo > Signing & Capabilities das eigene Team auswählen (Automatically manage signing). Falls nötig Bundle Identifier auf einen eigenen eindeutigen Wert ändern.
3. iPhone anschließen, entsperren, vertrauen und in Xcode als Run Destination wählen. Falls iOS dies anfordert, Entwicklermodus in Einstellungen > Datenschutz & Sicherheit aktivieren und iPhone neu starten.
4. Run (▶) klicken. Rumbo startet auf dem Gerät. Keine externen Pakete nötig.
5. Unter Rumbo > Einstellungen die spanische Stimme testen. Bei Bedarf in den iOS-Systemeinstellungen eine spanische Stimme installieren; offline im Flugmodus testen. Spracherkennung erfordert die lokale Unterstützung für es-MX, Mikrofon-/Spracherkennungsfreigabe. Kein Online-Fallback; Texteingabe bleibt nutzbar.

Bei einem kostenlosen Apple Personal Team laufen Provisioning-Profile nach sieben Tagen ab; die App muss erneut gebaut/installiert werden. Für eine längere Reise ist daher die Web-App/PWA eine Alternative oder eine länger gültige Signierung erforderlich. Siehe https://developer.apple.com/de/help/account/basics/about-your-developer-account/.

## HTML-Version
`Rumbo_ReiseSpanisch.html` im normalen Browser öffnen. Auf macOS/PC ist kein Server nötig. Datei aufbewahren. iOS-Dateivorschau kann JavaScript blockieren; für verlässliche iPhone-Nutzung das Xcode-Projekt oder die separat bereitgestellte PWA verwenden. Der Browser muss eine lokal verfügbare spanische Stimme anbieten, sonst ist Audio nicht verfügbar. Kein Mikrofon in der HTML-Version. Ein lokaler Dateipfad kann je nach Browser die dauerhafte Speicherung einschränken. Export/Import über Einstellungen sichern den Lernstand.

## Lernstrategie
Täglich ca. 20–30 Minuten: 10 Minuten Wiederholung, 10 Minuten neue Ausdrücke und Grammatik, 5–10 Minuten Dialoge laut sprechen. Der Vokabeltrainer plant korrekte Abrufe mit 1, 3, 7, 14 und 30 Tagen Abstand; Fehler werden nach 5 Minuten fällig. Bereits gelernte Einträge können jederzeit manuell wiederholt werden. Der Fortschrittswert „sicher“ zählt drei richtige Abrufe in Folge, ist aber keine offizielle Niveauzertifizierung. Die 28 Einheiten schreiten nach erreichten Tageszielen voran; alle Themen sind frei zugänglich. Der Einstiegscheck ist orientierend, nicht standardisiert. Dialoge sind geskriptete Rollenspiele, keine frei generierende KI. Antworten werden mit hinterlegten Varianten verglichen; andere gültige Formulierungen können unbewertet bleiben. Akzente und Satzzeichen werden tolerant behandelt; ñ bleibt eigenständig. Regionaler Wortschatz ist als solcher markiert, aber kein vollständiges Länderlexikon. Preise in Dialogen sind reine Übungsbeispiele.

## Quellcode
`SpanischReise/RumboApp.swift`: native SwiftUI-Hülle mit WKWebView, UserDefaults, AVSpeechSynthesizer und lokaler SFSpeechRecognizer-Anbindung. Die gesamte Lernoberfläche liegt in `SpanischReise/rumbo.html` (HTML/CSS/JavaScript), ohne externe Abhängigkeiten. `vocab.txt` enthält die editierbaren Einträge; `Quellmaterial/dialogs.py` enthält Dialoge und Grammatik, `Quellmaterial/template.html` die Oberfläche. Nach Änderungen `python3 Quellmaterial/build.py` ausführen; dadurch werden beide HTML-Dateien regeneriert. Lernstand lokal auf Gerät, keine eigenen Netzwerkaufrufe und kein Backend.

## Teststatus
HTML/JS im Chromium-Browser automatisiert durchgespielt: 20 gemischte Aufgaben, ein kompletter Dialog, eine Grammatiklektion, Wörterbuchsuche, Fortschrittsberechnung und Serialisierung/Wiederherstellung des Lernstands (simulierter LocalStorage; kein Browser-Neustart). JavaScript-Ausführung ohne Seitenfehler. Swift-Syntax und Xcode-Projektdatei geprüft; ein iOS-SDK-Build, Signierung, Installation, Mikrofon-/Audiotest auf iPhone waren in der Erstellungsumgebung nicht möglich. Vor Abreise im Flugmodus testen.

## Änderung 1.1
Statische Startseite mit zwölf aufklappbaren Reisephrasen und Hinweis auf JavaScript, wenn die interaktive Oberfläche nicht startet.
