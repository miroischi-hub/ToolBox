### Wo genau wird verhindert, dass ein Werkzeug doppelt reserviert wird? Zeigen Sie die Bedingung, die zwei Zeiträume als überlappend erkennt. ###

Die Prüfung erfolgt in der Datei loans/views.py, Zeile 41, innerhalb der Funktion book().

if active().filter(tool=tool, start__lt=e, end__gt=s).exists():
    raise ValidationError('Werkzeug bereits reserviert.')

Die entscheidende Bedingung lautet:

start__lt=e, end__gt=s


### Was geschieht, wenn ein Mitglied die URL zum Stornieren einer fremden Reservation direkt im Browser eingibt? ###



### Nennen Sie eine Geschäftsregel, die Sie im Client und auf dem Server prüfen, und erklären Sie, warum die Prüfung im Client allein nicht genügt. ###
