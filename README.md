# Rumbo – Reise-Spanisch 1.1

Drei eigenständige Versionen eines Deutsch-Spanisch-Lernprogramms für Mittelamerika.

| Version | Pfad | Nutzung |
|---|---|---|
| Native iOS-App | `ios/SpanischReise.xcodeproj` | In Xcode öffnen und signieren. |
| Offline-Web-App (PWA) | `docs/index.html` | Per HTTPS bereitstellen, in Safari öffnen und zum Home-Bildschirm hinzufügen. |
| HTML | `html/index.html` | In einem normalen Browser mit JavaScript öffnen. |

## GitHub Pages
Unter Settings → Pages „Deploy from a branch“ wählen, Branch `main`, Ordner `/docs` und speichern, sofern Pages für das Repository verfügbar ist. Die veröffentlichte URL in Safari öffnen. GitHub Pages kann Inhalte öffentlich zugänglich machen; vor Aktivierung die gewünschte Sichtbarkeit prüfen. Offline-Funktion erst nach vollständigem Cache-Aufbau im Flugmodus testen.

## Änderungen 1.1
Statische Startseite mit zwölf Reisephrasen, falls JavaScript in einer Dateivorschau nicht ausgeführt wird. Bei aktiviertem JavaScript wird die vollständige interaktive Oberfläche geladen. Der PWA-Cache wurde versioniert.

## Entwicklungsstand
Siehe `ios/README.md`. Keine iPhone-Installation oder Signierung in der Erstellungsumgebung getestet.

## Repository-Status
Initialisierung: Die oben genannten App-Dateien müssen noch aus dem Gesamtpaket importiert werden.
