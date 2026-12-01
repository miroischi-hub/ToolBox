## BPMN ##
<img width="2780" height="438" alt="image" src="https://github.com/user-attachments/assets/8f854cae-fafa-48ad-ac53-cf584f3166d4" />

## Funktionale Anforderungen ##
| ID | Aktivität | Prüfbare Anforderung | Quelle | MVP und Begründung |
|---|---|---|---|---|
| F01 | AK2 | Das System zeigt den Werkzeugkatalog mit Verfügbarkeit an. | Z1 | Ja – Grundfunktion |
| F02 | AK4 | Das System lehnt Ausleihdauern über sieben Tage ab. | Z2 | Ja – Geschäftsregel |
| F03 | AK4 | Das System verhindert mehr als drei gleichzeitig belegte Werkzeuge pro Mitglied. | Z2 | Ja – Geschäftsregel |
| F04 | AK4 | Das System akzeptiert Abhol- und Rückgabetermine nur samstags zwischen 09:00 und 12:00 Uhr. | Z3 | Ja – Depotöffnungszeiten |
| F05 | AK4 | Das System verhindert zeitlich überlappende Reservationen desselben Werkzeugs. | Z4 | Ja – Doppelbuchungen verhindern |
| F06 | AK4 | Das System lehnt Reservationen beschädigter und gesperrter Werkzeuge ab. | Z6 | Ja – Sicherheit |
| F07 | AK4 | Das System erlaubt Reservationen von Elektrowerkzeugen nur mit erfasster Einführung. | Z7 | Ja – Sicherheit |
| F08 | AK5 | Das System speichert gültige Reservationen mit Mitglied, Werkzeug und Zeitraum. | Z1 | Ja – Grundfunktion |
| F09 | AK7 | Mitglieder können nur eigene Reservationen stornieren. | Z10, Z12 | Ja – Zugriffsschutz |
| F10 | AK8 | Nur Freiwillige können eine Werkzeugausgabe erfassen. | Z5 | Ja – Berechtigung |
| F11 | AK8 | Freiwillige können den Erhalt der Barkaution von CHF 50 bei Elektrowerkzeugen erfassen. | Z8 | Ja – Geschäftsregel |
| F12 | AK10 | Freiwillige können den Rückgabezustand als in Ordnung, beschädigt oder unvollständig erfassen. | Z5, Z6 | Ja – Grundfunktion |
| F13 | AK11 | Beschädigte Werkzeuge bleiben bis zur Reparatur und Freigabe für Reservationen gesperrt. | Z6 | Ja – Sicherheit |
| F14 | AK12 | Bei ordnungsgemässer Rückgabe schliesst das System die Ausleihe ab und aktualisiert die Verfügbarkeit. | Z5, Z6 | Ja – Grundfunktion |
| F15 | Übergreifend | Telefonnummern sind für berechtigte Freiwillige, nicht für andere Mitglieder sichtbar. | Z9 | Ja – Datenschutz |
| F16 | AK4 | Das System verhindert Reservationen durch gesperrte Mitglieder. | Z11 | Ja – Durchsetzung der Sperre |
| F17 | Nebenprozess | Freiwillige können eine absolvierte Einführung erfassen. | Z7 | Ja – Berechtigungsverwaltung |
| F18 | Nebenprozess | Das System versendet vor dem Rückgabetermin eine E-Mail-Erinnerung. | Z13 | Nein – spätere Erweiterung |

## Risikoanalyse ##
Funktionales Risiko = Eintretenswahrscheinlichkeit (ETW) × Ausmass. Beide Faktoren liegen zwischen 1 und 5; das Sicherheitsrisiko ebenfalls zwischen 1 und 5. 1 bedeutet sehr gering, 5 sehr hoch.

| ID | ETW | Ausmass | Funkt. Risiko | Konkrete Bedrohung (wer, was, wie) | Sich.-Risiko |
|---|---:|---:|---:|---|---:|
| F01 | 3 | 2 | 6 | Mitglied ruft über manipulierte Anfragen interne Werkzeugdaten ab. | 2 |
| F02 | 3 | 3 | 9 | Mitglied manipuliert das Rückgabedatum für eine längere Ausleihe. | 3 |
| F03 | 4 | 3 | 12 | Mitglied umgeht die Mengenbegrenzung durch mehrere Anfragen. | 3 |
| F04 | 3 | 3 | 9 | Mitglied übermittelt einen unzulässigen Termin direkt an den Server. | 2 |
| F05 | 5 | 5 | 25 | Mitglied sendet gleichzeitige Reservationsanfragen und verursacht Doppelbuchungen. | 5 |
| F06 | 3 | 5 | 15 | Mitglied reserviert ein gesperrtes Werkzeug über eine direkte Anfrage. | 4 |
| F07 | 4 | 5 | 20 | Mitglied ohne Einführung umgeht die Berechtigungsprüfung durch manipulierte Anfragen. | 5 |
| F08 | 3 | 4 | 12 | Mitglied manipuliert die Mitglieds-ID beim Speichern. | 4 |
| F09 | 5 | 4 | 20 | Mitglied verändert die Reservations-ID in der URL und storniert fremde Reservationen. | 5 |
| F10 | 3 | 4 | 12 | Mitglied ruft die Ausgabefunktion ohne Freiwilligenberechtigung auf. | 5 |
| F11 | 3 | 3 | 9 | Mitglied manipuliert den Kautionsstatus über eine unberechtigte Anfrage. | 4 |
| F12 | 3 | 4 | 12 | Mitglied verändert den Werkzeugzustand über eine unberechtigte Anfrage. | 4 |
| F13 | 4 | 5 | 20 | Mitglied hebt eine Werkzeugsperre über eine unberechtigte Anfrage auf. | 5 |
| F14 | 3 | 3 | 9 | Mitglied meldet ein nicht zurückgegebenes Werkzeug über die Rücknahmefunktion als zurückgegeben. | 4 |
| F15 | 4 | 4 | 16 | Mitglied ruft fremde Telefonnummern über ungeschützte Seiten ab. | 5 |
| F16 | 3 | 4 | 12 | Gesperrtes Mitglied umgeht die Sperrprüfung durch eine direkte Anfrage. | 4 |
| F17 | 3 | 5 | 15 | Mitglied trägt sich über eine unberechtigte Anfrage selbst eine Einführung ein. | 5 |
| F18 | 2 | 2 | 4 | Angreifer missbraucht die Erinnerungsfunktion zum Versand unerwünschter E-Mails. | 2 |


## Risiko-Portfolio ##
- X-Achse: funktionales Risiko; niedrig 1–12, hoch 13–25.
- Y-Achse: Sicherheitsrisiko; niedrig 1–2, hoch 3–5.

### Portfolio (Textdiagramm)

<img width="878" height="779" alt="image" src="https://github.com/user-attachments/assets/fe4eacc0-4eba-4441-97bf-f932917aa3d9" />

| Quadrant | Bezeichnung | Anforderungen | Konsequenz für Umsetzung und Testtiefe |
|---|---|---|---|
| Q1 oben rechts | Hochkritisch | F05, F06, F07, F09, F13, F15, F17 | Prioritär robust implementieren und intensiv positiv, negativ und auf Missbrauch testen. |
| Q2 oben links | Sicherheitskritisch | F02, F03, F08, F10, F11, F12, F14, F16 | Sicherheitsmechanismen serverseitig umsetzen und gezielt auf Missbrauch testen. |
| Q3 unten links | Unkritisch | F01, F04, F18 | Mit normalem Aufwand implementieren und durch Funktionstests prüfen, sofern im MVP. |
| Q4 unten rechts | Funktionskritisch | Keine | Geschäftslogik sorgfältig umsetzen und Grenzwerte sowie Fehlerfälle testen. |

## Zuordnung zu Systemelemente ##
Die Zuordnung bezeichnet den primären Ort der verbindlichen Umsetzung. Client-Core bezeichnet hier grundlegende Darstellung und Bedienung, Client-Funktionalität interaktive Browserfunktionen und Server die verbindliche Geschäftslogik, Datenhaltung und Berechtigungen. Die genaue Definition des Unterrichtsmodells liegt nicht vor; diese Interpretation ist daher zu überprüfen.

| ID | Client-Core | Client-Funktionalität | Server | Begründung |
|---|:---:|:---:|:---:|---|
| F01 | X | | | Darstellung des Katalogs im Client; verbindliche Verfügbarkeit stammt vom Server. |
| F02 | | | X | Der Server muss die Ausleihdauer unabhängig von manipulierbaren Client-Eingaben prüfen. |
| F03 | | | X | Nur der Server kann die gespeicherten Belegungen verbindlich prüfen. |
| F04 | | | X | Die Terminregel muss auch bei direkten Anfragen gelten. |
| F05 | | | X | Überlappungen müssen anhand gespeicherter Reservationen auch bei gleichzeitigen Anfragen verhindert werden. |
| F06 | | | X | Der gespeicherte Sperrstatus darf nicht durch Client-Eingaben umgangen werden. |
| F07 | | | X | Der Server muss die gespeicherte Einführung des angemeldeten Mitglieds prüfen. |
| F08 | | | X | Der Server speichert die Reservation und leitet die Mitgliedsidentität aus der Anmeldung ab. |
| F09 | | | X | Der Server prüft den Eigentümer auch bei direkt aufgerufenen Stornierungs-URLs. |
| F10 | | | X | Die Freiwilligenrolle muss bei jeder Ausgabe serverseitig geprüft werden. |
| F11 | | | X | Nur berechtigte Freiwillige dürfen den verbindlichen Kautionsstatus ändern. |
| F12 | | | X | Der Server prüft Rolle und zulässige Zustandswerte vor dem Speichern. |
| F13 | | | X | Die Sperre und deren Aufhebung müssen zentral gespeichert und gegen unberechtigte Änderungen geschützt werden. |
| F14 | | | X | Nur berechtigte Rücknahmen dürfen den Ausleihstatus und die Verfügbarkeit ändern. |
| F15 | | | X | Unberechtigten Mitgliedern dürfen Telefonnummern gar nicht erst übermittelt werden. |
| F16 | | | X | Die Mitgliedersperre muss unabhängig vom Client verbindlich geprüft werden. |
| F17 | | | X | Nur berechtigte Freiwillige dürfen Einführungen verbindlich erfassen. |
| F18 | | | X | Zeitgesteuerter E-Mail-Versand erfolgt unabhängig vom Browser; nicht im MVP. |

Clientseitige Zusatzprüfungen (Client-Funktionalität) können beispielsweise bei F02 und F04 sofortige Rückmeldungen geben. Sie ersetzen niemals die serverseitige Prüfung. F01 umfasst neben der Darstellung auch eine serverseitige Verfügbarkeitsberechnung; die Tabelle markiert primär die Darstellung.

### Analyse-Freeze

Nach Teil A wird die eigene Analyse abgegeben und nicht nachträglich überschrieben. Spätere Korrekturen werden als Befunde im PDCA-Protokoll dokumentiert.

