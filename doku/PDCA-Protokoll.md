# ToolBox – PDCA-Protokoll (C3)

## Plan
- Befund: Die manuellen Prüfungen meldeten keine Funktionsfehler. Insbesondere T08 belegte zunächst nicht den direkten serverseitigen Zugriffsschutz. Der erste Django-Testlauf meldete `NO TESTS RAN`.
- Ursache: Automatisierte Prüfungen fehlten; die Testtiefe war für kritische Anforderungen nicht ausreichend nachgewiesen.
- Massnahme: Vier Django-Tests für T02, T04, T06 und T08 ergänzen.
- Messbares Erfolgskriterium: Vier Tests inklusive eines direkten Sicherheitstests werden ausgeführt und bestehen. Weitere Sicherheitsnachweise bleiben separat offen.

## Do
- `loans/tests.py` ergänzt; direkte POST-Anfragen und Datenbankzustände werden geprüft.
- Commit vorher: `f6ce36e` – Dokumentation und offener Pruefstatus.
- Commit nachher: `283ba48` – C2: Automatisierte Tests F05 F06 F07 F09.
- Keine Änderung der Geschäftslogik.

## Check
- Gemeldeter lokaler Testlauf: `Ran 4 tests in 0.201s`, `OK`.
- Erfolgskriterium erreicht: ja, für die vier automatisierten Tests.
- T08 prüft einen direkten fremden Stornierungs-POST und den unveränderten Reservationsstatus.
- T12 und T14 sind noch nicht durch direkte Sicherheitsprüfungen nachgewiesen.

## Act – Vorschlag zur persönlichen Bestätigung
- A4, Quadrant oben rechts: Die bisherige Vorgabe zur intensiven Prüfung sollte um konkrete automatisierte serverseitige Prüfungen und Datenbankassertionen ergänzt werden.
- Bezug zu F09/T08: Eine ausgeblendete Funktion allein genügt nicht als Berechtigungsnachweis.
- Künftig kritische Anforderungen mit konkreten Sicherheitsprüfungen verbinden und die Tests nach Änderungen erneut ausführen.
- Die eingefrorene Analyse bleibt unverändert. Die genaue Stelle in der eigenen abgegebenen Analyse und die Übernahme dieser Massnahme sind vom Verfasser zu bestätigen.

Der Zyklus dokumentiert eine Verbesserung der Testabdeckung, keinen behobenen Fehler der Geschäftslogik. Die Act-Bestätigung und weitere Sicherheitsnachweise bleiben offen.
