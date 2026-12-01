from datetime import datetime, timedelta, time
from django.contrib.auth.models import Group, User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from .models import Profile, Tool, Reservation


class ReservationTests(TestCase):
    def setUp(self):
        group, _ = Group.objects.get_or_create(name='Mitglied')
        self.anna = User.objects.create_user(username='anna')
        self.ben = User.objects.create_user(username='ben')
        for user, trained in [(self.anna, True), (self.ben, False)]:
            user.groups.add(group)
            Profile.objects.update_or_create(user=user, defaults={'trained': trained})
        self.hammer = Tool.objects.create(name='Hammer')
        day = timezone.localdate() + timedelta(days=1)
        day += timedelta(days=(5 - day.weekday()) % 7)
        self.start = timezone.make_aware(datetime.combine(day, time(9, 9)))
        self.end = timezone.make_aware(datetime.combine(day, time(11, 9)))

    def book(self, user, tool):
        self.client.force_login(user)
        return self.client.post(reverse('book', args=[tool.pk]), {
            'start': self.start.strftime('%Y-%m-%dT%H:%M'),
            'end': self.end.strftime('%Y-%m-%dT%H:%M'),
        })

    def test_T02_double_booking(self):
        # T02 / F05
        self.assertEqual(self.book(self.anna, self.hammer).status_code, 302)
        response = self.book(self.ben, self.hammer)
        self.assertContains(response, 'Werkzeug bereits reserviert.')
        self.assertEqual(Reservation.objects.filter(tool=self.hammer).count(), 1)
        self.assertFalse(Reservation.objects.filter(member=self.ben).exists())

    def test_T04_blocked_tool(self):
        # T04 / F06
        self.hammer.blocked = True
        self.hammer.save()
        response = self.book(self.anna, self.hammer)
        self.assertContains(response, 'Werkzeug oder Mitglied nicht berechtigt.')
        self.assertFalse(Reservation.objects.filter(tool=self.hammer).exists())

    def test_T06_training_required(self):
        # T06 / F07
        tool = Tool.objects.create(name='Elektrowerkzeug', electric=True)
        response = self.book(self.ben, tool)
        self.assertContains(response, 'Werkzeug oder Mitglied nicht berechtigt.')
        self.assertFalse(Reservation.objects.filter(tool=tool).exists())

    def test_T08_foreign_cancellation(self):
        # T08 / F09 - Sicherheitstest: direkter POST als fremdes Mitglied
        reservation = Reservation.objects.create(member=self.anna, tool=self.hammer,
                                                 start=self.start, end=self.end)
        self.client.force_login(self.ben)
        response = self.client.post(reverse('cancel', args=[reservation.pk]))
        self.assertEqual(response.status_code, 404)
        reservation.refresh_from_db()
        self.assertEqual(reservation.status, 'reserved')
