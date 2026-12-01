# ToolBox – PDCA-Protokoll (C3)

## Status: vorbereitet, Zyklus noch nicht abgeschlossen

### Plan

- Befund: T08, T12 und T14 liefern positive manuelle Rückmeldungen, aber keine dokumentierten serverseitigen Sicherheitsnachweise. `python manage.py test` fand 0 Tests.
- Vermutete Ursache: Die bisherige Prüfung weist die serverseitige Durchsetzung der Berechtigungen nicht ausreichend nach. Ein Fehler im Anwendungscode ist bisher nicht nachgewiesen.
- Geplante Massnahme: Eigene Sicherheitstestfälle konkretisieren und als Django-TestCases umsetzen.
- Messbares Erfolgskriterium: Mindestens vier automatisierte Tests, darunter mindestens ein Sicherheitstest, werden erkannt und erfolgreich ausgeführt. Die drei geforderten Sicherheitstests werden nachvollziehbar dokumentiert.

### Do

- Umgesetzte Änderung: offen.
- Commit-Hash vorher: offen.
- Commit-Hash nachher: offen.

### Check

- Wiederholungstest: ausstehend.
- Tatsächliches Ergebnis: ausstehend.
- Erfolgskriterium erreicht: noch nicht nachgewiesen.

### Act

- Dauerhafte Änderung des Testvorgehens: nach Auswertung festlegen.
- Betroffene Analysezeile: anhand der eingefrorenen Analyse selbst bestimmen.
- Analyse-Freeze unverändert lassen; Erkenntnisse hier dokumentieren.

Ein vollständiger PDCA-Zyklus ist erst nach tatsächlicher Umsetzung, Wiederholungsprüfung und dokumentierter Rückwirkung auf die Analyse nachgewiesen.

