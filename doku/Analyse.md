### BPMN ###
<img width="2780" height="438" alt="image" src="https://github.com/user-attachments/assets/8f854cae-fafa-48ad-ac53-cf584f3166d4" />

### Funktionale Anforderungen ###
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

### Risikoanalyse ###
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

### Risiko-Portfolio ###


### Zuordnung zu Systemelemente ###
