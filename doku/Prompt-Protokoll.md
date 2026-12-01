# Prompt-Protokoll – ToolBox

**Stand:** 01.12.2026

Auszug der funktionalen Prompts zur Implementierung und automatisierten Prüfung. Nachträglich aus dem Chat rekonstruiert; ursprüngliche Prompt-IDs bleiben erhalten.

## 1. Funktionale Umsetzung

### P1 – Django-App erstellen

**Anforderungs-IDs:** F01–F17

**Prompt (gekürzt):** «gerne» (Zustimmung zur Erstellung der vollständigen Django-App mit SQLite, Seed und Geschäftsregeln)

**KI-Ergebnis:** Projekt, Migration, Seed, Oberfläche und Serverlogik erstellt

**Entscheid:** Übernommen

**Begründung:** MVP-Entwurf; Start und Login später bestätigt

---

## 2. Funktionale Tests

### P9 – Fehlende Tests

**Anforderungs-IDs:** F05 F06 F07 F09

**Prompt (gekürzt):** «Found 0 test(s). … NO TESTS RAN»

**KI-Ergebnis:** Fehlende oder nicht erkannte Tests festgestellt; Quelldateien angefordert

**Entscheid:** Weiterverfolgt

**Begründung:** Systemprüfung erfolgreich, aber keine Testabdeckung nachgewiesen

---

### P12 – Automatisierte Tests erstellen

**Anforderungs-IDs:** F05 F06 F07 F09

**Prompt (gekürzt):** Upload von models.py, views.py und urls.py nach Aufforderung zur Testcode-Erstellung

**KI-Ergebnis:** tests.py mit vier Django-Tests T02, T04, T06, T08 erstellt

**Entscheid:** Übernommen

**Begründung:** Testcode auf tatsächliche Modelle und Endpunkte abgestimmt; Ausführung zunächst offen

---

### P13 – Testerkennung

**Anforderungs-IDs:** F05 F06 F07 F09

**Prompt (gekürzt):** «no tests ran»

**KI-Ergebnis:** Speicherort, Dateiname und gezielter Aufruf loans.tests vorgeschlagen

**Entscheid:** Korrigiert

**Begründung:** Erster Aufruf erkannte keine Tests; genaue Ursache nicht bestätigt

---

### P14 – VS Code und Testlauf

**Anforderungs-IDs:** F05 F06 F07 F09

**Prompt (gekürzt):** «muss ich vs code neu starten?»

**KI-Ergebnis:** Neustart nicht erforderlich; Datei speichern und python manage.py test loans.tests -v 2 ausführen

**Entscheid:** Übernommen

**Begründung:** Danach meldete Nutzer vier Tests in 0.201 s und OK

---

## Nachweis und Einschränkungen

- `283ba48` – C2: Automatisierte Tests F05 F06 F07 F09.
- Vier automatisierte Tests bestanden (0.201 s, OK); 14 manuelle Prüfungen positiv zurückgemeldet.
- Die Anforderungs-IDs wurden nachträglich zugeordnet. Der ursprüngliche Implementierungsauftrag war ein Sammelauftrag; einzelne funktionale Prompts sind nicht belegt.
- P13 dokumentiert eine Korrektur des Testvorgehens, keine nachgewiesene Korrektur des Anwendungscodes.
- Nicht alle serverseitigen Sicherheitsnachweise sind abgeschlossen.
