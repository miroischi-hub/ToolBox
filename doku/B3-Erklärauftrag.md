## Wo genau wird verhindert, dass ein Werkzeug doppelt reserviert wird? Zeigen Sie die Bedingung, die zwei Zeiträume als überlappend erkennt. ##

Die Prüfung erfolgt in der Datei loans/views.py, Zeile 41, innerhalb der Funktion book().

if active().filter(tool=tool, start__lt=e, end__gt=s).exists():
    raise ValidationError('Werkzeug bereits reserviert.')

Die entscheidende Bedingung lautet:

start__lt=e, end__gt=s




## Was geschieht, wenn ein Mitglied die URL zum Stornieren einer fremden Reservation direkt im Browser eingibt? ##

Die Stornierung einer fremden Reservation wird serverseitig verhindert. Die entsprechende Prüfung befindet sich in loans/views.py, Zeilen 48–54, in der Funktion cancel().

@login_required
@require_POST
@transaction.atomic
def cancel(request,pk):
    check(request.user,'Mitglied')
    r=get_object_or_404(Reservation,pk=pk,member=request.user,status='reserved')
    r.status='cancelled'; r.save(update_fields=['status']); return redirect('home')

Es gibt zwei Schutzmechanismen:
- Zeile 49 – @require_POST: Wird die URL direkt im Browser eingegeben, entsteht eine GET-Anfrage. Diese wird mit HTTP 405 (Method Not Allowed) abgelehnt.
- Zeile 53 – member=request.user: Sollte das angemeldete Mitglied eine gültige POST-Anfrage manipulieren, wird geprüft, ob ihm die Reservation gehört. Bei einer fremden Reservation erhält es HTTP 404 (Not Found).




## Nennen Sie eine Geschäftsregel, die Sie im Client und auf dem Server prüfen, und erklären Sie, warum die Prüfung im Client allein nicht genügt. ##

Eine geeignete Geschäftsregel ist F06 – Gesperrte Werkzeuge dürfen nicht reserviert werden.

Client: Bei einem gesperrten Werkzeug sollte die Schaltfläche zum Reservieren ausgeblendet oder deaktiviert werden.

Server: In loans/views.py, Zeile 40, innerhalb der Funktion book(), wird unter anderem folgende Bedingung geprüft:
tool.blocked

Warum genügt die Client-Prüfung allein nicht?

Ein Mitglied kann den HTML-Code im Browser manipulieren oder eine POST-Anfrage direkt an den Server senden. Ohne serverseitige Prüfung könnte dadurch trotz deaktivierter Schaltfläche ein gesperrtes Werkzeug reserviert werden.
