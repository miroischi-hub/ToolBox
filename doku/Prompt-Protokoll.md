# Prompt-Protokoll – ToolBox

Stand: 01.12.2026. Nachträgliche Zusammenstellung tatsächlich geführter Chat-Nachrichten; kein lückenlos während der Umsetzung geführtes Protokoll.

| Nr. | Anf-IDs | Prompt (gekürzt) | KI-Ergebnis | Entscheid | Begründung |
|---|---|---|---|---|---|
| P1 | F01–F17 | «gerne» (Zustimmung zur Erstellung der vollständigen Django-App mit SQLite, Seed und Geschäftsregeln) | Projekt, Migration, Seed, Oberfläche und Serverlogik erstellt | Übernommen | MVP-Entwurf; Start und Login später bestätigt |
| P2 | F01–F17 (Umgebung) | «ich habe nun den ordner in VScode geöffnet und django installiert. was muss ich nun machen?» | Startanleitung mit migrate, seed und runserver | Korrigiert | Der vorausgesetzte Python-Befehl war nicht verfügbar |
| P3 | F01–F17 (Umgebung) | Fehlermeldung: «Python wurde nicht gefunden» | Alternative über py und virtuelle Umgebung | Verworfen als unmittelbarer Lösungsweg | Auch py wurde laut Terminal nicht erkannt |
| P4 | F01–F17 (Umgebung) | «py ... wird nicht ... erkannt» | Installation über winget und erneuter Start von VS Code vorgeschlagen | Erfolg nicht bestätigt | Nutzer meldete weiterhin denselben Fehler |
| P5 | F01–F17 (Umgebung) | «geht nicht immernoch selber fehler» | Prüfung des Installationspfads und der App-Ausführungsaliase vorgeschlagen | Nicht bestätigt | Keine Ausgabe der Diagnosebefehle vorliegend |
| P6 | F01–F17 (Umgebung) | «nocheinmal zum starten der app. muss ich in vs code python und django downloaden?» | Unterschied zwischen Erweiterung und Python-Installation erklärt; Installation und PATH beschrieben | Übernommen | Benutzer bestätigte anschliessend «hat funktioniert» |
| P7 | F01–F17 (Umgebung) | «hat funktioniert» | Virtuelle Umgebung, Abhängigkeiten, Migration, Seed, Serverstart und Login angeleitet | Übernommen | Benutzer markierte alle acht Einrichtungsschritte als erledigt |

| P8 | Dokumentation B1–B3 | «kannst du mit zuerst für die Aufgabe B die Markdowns erstellen?» | README, Prompt-Protokoll und B3-Vorlage | Übernommen als Vorbereitung | B3 bleibt eigenständig zu beantworten |
| P9 | F05 F06 F07 F09 | «Found 0 test(s). … NO TESTS RAN» | Fehlende oder nicht erkannte Tests festgestellt; Quelldateien angefordert | Weiterverfolgt | Systemprüfung erfolgreich, aber keine Testabdeckung nachgewiesen |
| P10 | F05 F06 F07 F09 F13 F15 F17 | «ich habe die applikation offen … sage mir was ich testen soll (test für test)» | Schrittweise Begleitung der manuellen Prüfungen T01–T14 | Übernommen | 14 positive Rückmeldungen; konkrete Eingaben teilweise nicht dokumentiert, serverseitige Sicherheitsnachweise teilweise offen |
| P11 | F15 | «t11 wird doch angezeigt» | Ursprüngliche Einstufung von T11 als gescheitert korrigiert | Korrigiert | Nutzer bestätigte Sichtbarkeit der Telefonnummer für Freiwillige; kein nachgewiesener Codefehler |
| P12 | F05 F06 F07 F09 | Upload von models.py, views.py und urls.py nach Aufforderung zur Testcode-Erstellung | tests.py mit vier Django-Tests T02, T04, T06, T08 erstellt | Übernommen | Testcode auf tatsächliche Modelle und Endpunkte abgestimmt; Ausführung zunächst offen |
| P13 | F05 F06 F07 F09 | «no tests ran» | Speicherort, Dateiname und gezielter Aufruf loans.tests vorgeschlagen | Korrigiert | Erster Aufruf erkannte keine Tests; genaue Ursache nicht bestätigt |
| P14 | F05 F06 F07 F09 | «muss ich vs code neu starten?» | Neustart nicht erforderlich; Datei speichern und python manage.py test loans.tests -v 2 ausführen | Übernommen | Danach meldete Nutzer vier Tests in 0.201 s und OK |
| P15 | F05 F06 F07 F09 | «es steht ok» | Git-Commit der Testdatei angeleitet | Übernommen | Commit 283ba48 vom Nutzer bestätigt |
| P16 | F05 F06 F07 F09 | Git-Ausgabe mit 283ba48 und f6ce36e | Testprotokoll und PDCA-Dokumentation aktualisiert | Übernommen als Dokumentationsentwurf | Tatsächliche Testergebnisse und Commit-Hashes verwendet; Act-Vorschlag noch persönlich zu bestätigen |
| P17 | Dokumentation D | «bitte reflexion schreiben» | Gedankenstützen statt fertiger Reflexion | Eigenleistung offen | Teil D ist ohne KI zu verfassen |
| P18 | Dokumentation B2/C2/C3 | «bitte promt protokoll aktualisieren» | Bestehendes Protokoll um Testphase, Korrekturen und Git-Nachweise ergänzt | Zur Prüfung durch Benutzer | Nachträgliche Rekonstruktion transparent dokumentiert |

## Git-Nachweis
- `283ba48` – C2: Automatisierte Tests F05 F06 F07 F09 (durch Terminalausgabe bestätigt)
- `f6ce36e8ec3f28b308834258a276785c5e453eee` – Dokumentation und offener Pruefstatus
- `dcd175c60dc5707dd7d2bb69c2964bf2f63e629d` – F01 F08 F10 F12 F17: Oberflaeche, Migration und Seed-Daten
- `7e77a07fa1ee94757af9637a72be21409b31eb30` – F02 F03 F04 F05 F06 F07 F08 F09 F10 F11 F12 F13 F14 F15 F16 F17: Serverlogik und Rollen
- `64302cd77a140166c4799c88f63fefc29ade565d` – F01 F08: Django Grundstruktur und Datenmodell

Die Code-Commits stammen aus einem einzigen KI-Auftrag. Die Korrektur P2/P3 betrifft die Startanleitung, nicht den Anwendungscode. Eine tatsächlich umgesetzte Korrektur eines KI-Codevorschlags ist noch nicht nachgewiesen. F18 ist bewusst nicht im MVP.

## Stand B1/B2

Die Einrichtung inklusive Login wurde vom Benutzer bestätigt. 14 manuelle Prüfungen wurden positiv zurückgemeldet; vier automatisierte Tests wurden mit OK abgeschlossen (0.201 s). Die vollständige Funktionalität und alle Sicherheitsnachweise sind damit noch nicht nachgewiesen. Das Protokoll wurde nachträglich aus dem Chat rekonstruiert; die Vorgabe eines laufend geführten Protokolls ist daher nur teilweise erfüllt. Die Anforderungs-IDs wurden den tatsächlichen Kurzprompts nachträglich zugeordnet.

## Stand C2/C3

- Vorher: 0 erkannte Tests; Systemprüfung ohne Beanstandungen.
- Nachher: 4 Tests, 0.201 s, OK (Benutzerrückmeldung).
- PDCA: f6ce36e → 283ba48; Verbesserung der Testabdeckung, keine Änderung der Geschäftslogik.
- Act: verbindliche automatisierte Prüfungen kritischer Anforderungen als Vorschlag; persönliche Bestätigung offen.
- P10 dokumentiert die KI-Begleitung bei den manuellen Prüfungen; C1 verlangt eigenständiges Testfall-Design. Die Anforderungszuordnung und die Protokolleinträge wurden nachträglich rekonstruiert.
- P11 und P13 dokumentieren tatsächliche Korrekturen der Einstufung bzw. des Vorgehens, nicht eine Korrektur des Anwendungscodes.
- Ein weiterer Dokumentationscommit wurde vorgeschlagen, aber nicht durch eine Terminalausgabe bestätigt.
