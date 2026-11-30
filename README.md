# KI-Kosmos Dashboard – GitHub Pages

**Ohne API-Schlüssel, ohne Python-Installation auf deinem PC.** GitHub Actions ruft Börsenkurse auf dem GitHub-Server über `yfinance` (inoffizielle Yahoo-Finance-Anbindung) ab. GitHub Pages zeigt nur die gespeicherten Ergebnisse. Der Browser fragt keine Börsendienste direkt ab.

## Einmalige Einrichtung

1. Kostenloses Konto bei https://github.com anlegen/anmelden.
2. Neues **öffentliches** Repository namens `ki-kosmos-dashboard` erstellen (ohne README oder andere Vorlagen).
3. **Alle Dateien und Ordner aus diesem ZIP** in das Repository hochladen (GitHub: Add file → Upload files → Commit changes). Wichtig: `.github/workflows/update.yml` muss mitsamt Ordnerstruktur hochgeladen werden. Wenn der Browser versteckte Ordner beim Hochladen auslässt, die Workflow-Datei über GitHub direkt unter `.github/workflows/update.yml` erstellen.
4. Repository → **Settings → Pages → Build and deployment → Deploy from a branch** → Branch `main`, Ordner `/ (root)` → Save.
5. Repository → **Actions → Kursdaten aktualisieren → Run workflow** einmal starten. Wenn GitHub nach Bestätigung für Workflows fragt, bestätigen.
6. Sobald der Lauf erfolgreich ist, erscheint `data/quotes.json` mit echten Kurswerten. Dashboard unter `https://DEIN-BENUTZERNAME.github.io/ki-kosmos-dashboard/` öffnen und als Lesezeichen speichern.

## Aktualisierung

- Kursabrufe werktags 06:15, 16:15, 23:15 UTC sowie samstags 06:15 UTC (GitHub-Zeitpläne können sich verzögern).
- Tagesperformance: letzter abgeschlossener Handelstag vs. vorheriger Handelstag je Börse.
- Wochenperformance: Schlusskurs der letzten abgeschlossenen Handelswoche gegenüber der Vorwoche. Ein neuer Wochenwert wird erst nach Abschluss des Freitags (US-Handel) berücksichtigt.
- Beim Öffnen und per Schaltfläche lädt die Seite die fertige Datei; bei geöffnetem Dashboard alle 15 Minuten.
- Bei Kursfehlern bleiben vorherige gültige Daten erhalten. Es gibt keine erfundenen Kurse.

## Grenzen

Yahoo Finance ist keine offizielle garantierte API. Rate-Limits, Symboländerungen, Delistings und Datenlücken sind möglich. `yfinance` kann ausfallen. Die kostenlose GitHub-Actions-Nutzung für öffentliche Repositories unterliegt den aktuellen GitHub-Regeln. Bei manchen Börsen können Schlusskurse zeitverzögert sein. Die Logos werden als Favicons von externen Domains geladen und entsprechen nicht zwingend offiziellen Wortmarken. Die Datei enthält die Kürzel ANT und SPCX wie vom Nutzer gewünscht; ob die Datenquelle für diese Symbole tatsächlich historische Kurse liefert, wird erst beim ersten Workflow-Lauf ersichtlich.

**Hinweis:** Die Dateien sind vorbereitet und lokal auf Struktur/Syntax geprüft. Ein echter GitHub-Pages-Start und Live-Kursabruf erfordern ein GitHub-Konto und konnten hier nicht vollständig ausgeführt werden.
