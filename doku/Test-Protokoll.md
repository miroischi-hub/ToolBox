# ToolBox – Testprotokoll (Teil C)

## C1 – Manuelle Testreihe

Grundlage: Risiko-Portfolio A4. Die folgenden Ergebnisse beruhen auf den Rückmeldungen während der manuellen Prüfung. Nicht mitgeteilte Testdaten werden nicht ergänzt. Risikoangaben: funktional / Sicherheit.

| Test-ID | Anf-ID | Risiko | Vorbedingung | Schritte / Eingabe | Erwartet | Tatsächlich | Status |
|---|---|---|---|---|---|---|---|
| T01 | F05 | 25/5 | Mitglied anna | Hammer, 05.12.2026 09:09–11:09 reservieren | Buchung erfolgreich | Buchung erfolgreich | Bestanden |
| T02 | F05 | 25/5 | Bestehende Reservation | Doppelbuchung versuchen; genauer Zeitraum und Benutzer nicht dokumentiert | Ablehnung | Doppelbuchung verhindert | Bestanden gemäss Rückmeldung |
| T03 | F06 | 15/4 | Intaktes Werkzeug | Hammer reservieren; Zeitraum nicht dokumentiert | Reservation möglich | Funktioniert | Bestanden |
| T04 | F06 | 15/4 | Beschädigtes Werkzeug | Reservationsmöglichkeit prüfen | Werkzeug gesperrt | Werkzeug gesperrt | Sichtprüfung bestanden |
| T05 | F07 | 20/5 | Mitglied mit Einführung | Elektrowerkzeug reservieren | Reservation möglich | Reservation möglich | Bestanden |
| T06 | F07 | 20/5 | Mitglied ohne Einführung | Elektrowerkzeug reservieren | Ablehnung | Reservation nicht möglich | Bestanden |
| T07 | F09 | 20/5 | Eigene Reservation | Stornierung prüfen | Stornierung möglich | Stornierung möglich | Bestanden |
| T08 | F09 | 20/5 | Fremde Reservation | Fremde Stornierung prüfen; Angriffsweg nicht dokumentiert | Keine Stornierung | Nicht möglich | Manuell bestanden; serverseitig durch C2 geprüft |
| T09 | F13 | 20/5 | Rücknahme eines beschädigten Werkzeugs | Automatische Sperrung prüfen | Automatische Sperrung | Funktioniert | Bestanden |
| T10 | F13 | 20/5 | Gesperrtes Werkzeug | Fortbestehen der Sperre prüfen | Sperre bleibt bestehen | Funktioniert | Bestanden |
| T11 | F15 | 16/5 | Freiwilligenrolle | Telefonnummer eines Mitglieds einsehen | Sichtbar | Sichtbar (korrigierte Rückmeldung) | Bestanden |
| T12 | F15 | 16/5 | Mitgliedsrolle | Sichtbarkeit fremder Telefonnummer prüfen | Nicht sichtbar | Nicht sichtbar | Sichtprüfung bestanden; Sicherheitsnachweis offen |
| T13 | F17 | 15/5 | Freiwilligenrolle | Einführung erfassen und speichern | Speicherung möglich | Speicherung erfolgreich | Bestanden |
| T14 | F17 | 15/5 | Mitgliedsrolle | Unberechtigte Einführung prüfen; Angriffsweg nicht dokumentiert | Nicht möglich | Nicht möglich | Gemäss Rückmeldung bestanden; Sicherheitsnachweis offen |

## Auswertung

- 14 positive manuelle Rückmeldungen, keine gemeldeten Funktionsfehler.
- T08 ist durch C2 serverseitig nachgewiesen. T12 und T14 bleiben ohne dokumentierten direkten Angriffsversuch; drei vollständige Sicherheitstests sind noch nicht nachgewiesen.
- Nicht genannte Benutzer, Werkzeugnamen, Zeiträume und konkrete Eingaben sind nicht dokumentiert.
- Das Protokoll wurde nachträglich mit KI aus den tatsächlichen Rückmeldungen zusammengestellt. Die Prüfbereiche wurden im Dialog vorgegeben; die eigenständige Testfall-Spezifikation ist nicht vollständig dokumentiert.

## C2 – Automatisierte Tests

Bisherige Terminalausgabe:

```text
Found 0 test(s).
System check identified no issues (0 silenced).

----------------------------------------------------------------------
Ran 0 tests in 0.000s

NO TESTS RAN
```

Systemprüfung ohne gemeldete Probleme; zunächst keine Tests ausgeführt.

Nach Ergänzung von `loans/tests.py` meldete der Benutzer vier ausgeführte Tests in 0.201 Sekunden und bestätigte `OK`.

| Test-ID | Automatisierte Prüfung | Ergebnis |
|---|---|---|
| T02 | Überlappende Buchung per POST; nur eine Reservation bleibt | Bestanden |
| T04 | POST für gesperrtes Werkzeug; keine Reservation entsteht | Bestanden |
| T06 | POST ohne Einführung; keine Reservation entsteht | Bestanden |
| T08 | Fremder Stornierungs-POST; HTTP 404, Status bleibt reserved | Bestanden |

Commit: `283ba48` (C2: Automatisierte Tests F05 F06 F07 F09).
Die Ergebnisse beruhen auf der gemeldeten lokalen Ausführung, nicht auf einer unabhängigen Wiederholung durch KI.
