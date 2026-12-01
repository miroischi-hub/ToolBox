# ToolBox
Lokaler Django-Entwicklungsprototyp, Python 3.10+, SQLite.

```sh
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed
python manage.py runserver
```
Öffne http://127.0.0.1:8000/. Demo-Passwort für alle: `ToolboxDemo123!`.

| Login | Rolle |
|---|---|
| anna | Mitglied mit Einführung |
| ben | Mitglied |
| clara | Mitglied |
| depot | Freiwillige |

Sperren durch Vorstand können im MVP über `python manage.py shell` gepflegt werden (Profile.blocked_until); keine automatische Verspätungszählung. Unvollständige Werkzeuge werden vorsorglich gesperrt. Freiwillige bestätigen die Reparatur durch Freigabe. Zeiträume sind halboffen, angrenzende Reservationen erlaubt; Ausgabe/Rücknahme erfassen tatsächliche Vorgänge auch ausserhalb der geplanten Termine. Kaution wird erfasst, nicht eingezogen. F18 nicht umgesetzt. Nur lokal verwenden, DEBUG und Demo-Passwörter sind nicht produktionsgeeignet.

## Prüfstatus

- Python-Installation, virtuelle Umgebung, Django-Installation, Migration, Seed, Serverstart und Login: vom Benutzer als erfolgreich bestätigt.
- Python-Syntax: bei der Erstellung geprüft.
- Systemprüfung (`python manage.py check`) und automatisierte Tests (`python manage.py test`): Ergebnisse noch nicht übermittelt.
- Gleichzeitige Schreibzugriffe, mobile Bedienung und vollständige Geschäftsregeln sind noch zu prüfen.

## Git

Die ursprüngliche Projektversion enthält vier Commits. Mit `git log --oneline` lassen sich diese lokal kontrollieren.
