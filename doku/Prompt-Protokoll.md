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

## Git-Nachweis
- `f6ce36e8ec3f28b308834258a276785c5e453eee` – Dokumentation und offener Pruefstatus
- `dcd175c60dc5707dd7d2bb69c2964bf2f63e629d` – F01 F08 F10 F12 F17: Oberflaeche, Migration und Seed-Daten
- `7e77a07fa1ee94757af9637a72be21409b31eb30` – F02 F03 F04 F05 F06 F07 F08 F09 F10 F11 F12 F13 F14 F15 F16 F17: Serverlogik und Rollen
- `64302cd77a140166c4799c88f63fefc29ade565d` – F01 F08: Django Grundstruktur und Datenmodell

Die Code-Commits stammen aus einem einzigen KI-Auftrag. Die Korrektur P2/P3 betrifft die Startanleitung, nicht den Anwendungscode. Eine tatsächlich umgesetzte Korrektur eines KI-Codevorschlags ist noch nicht nachgewiesen. F18 ist bewusst nicht im MVP.

## Stand B1/B2

Die Einrichtung inklusive Login wurde vom Benutzer bestätigt. Die vollständige Funktionalität ist noch nicht nachgewiesen. Das Protokoll wurde nachträglich aus dem Chat rekonstruiert; die Vorgabe eines laufend geführten Protokolls ist daher nur teilweise erfüllt. Die Anforderungs-IDs wurden den tatsächlichen Kurzprompts nachträglich zugeordnet.

