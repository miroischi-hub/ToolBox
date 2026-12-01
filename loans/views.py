from datetime import timedelta
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied, ValidationError
from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseBadRequest
from django.utils import timezone
from django.views.decorators.http import require_POST
from django import forms
from .models import Tool, Reservation, Profile

def role(user,name): return user.groups.filter(name=name).exists()
def check(user,name):
    if not role(user,name): raise PermissionDenied
class BookingForm(forms.Form):
    start=forms.DateTimeField(widget=forms.DateTimeInput(attrs={'type':'datetime-local'}))
    end=forms.DateTimeField(widget=forms.DateTimeInput(attrs={'type':'datetime-local'}))

def active(): return Reservation.objects.filter(status__in=['reserved','issued'])
def opening(dt):
    t=timezone.localtime(dt)
    return t.weekday()==5 and 9*3600 <= t.hour*3600+t.minute*60+t.second <= 12*3600
@login_required
def home(request):
    volunteer=role(request.user,'Freiwillige')
    rows=active().select_related('tool','member','member__profile')
    return render(request,'loans/home.html',{'tools':Tool.objects.all(),'rows':rows if volunteer else rows.filter(member=request.user),'schedule':active().values('tool_id','start','end','status'),'volunteer':volunteer,'member':role(request.user,'Mitglied'),'profiles':Profile.objects.filter(user__groups__name='Mitglied') if volunteer else []})
@login_required
def book(request,pk):
    check(request.user,'Mitglied')
    tool=get_object_or_404(Tool,pk=pk)
    form=BookingForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        s,e=form.cleaned_data['start'],form.cleaned_data['end']
        try:
            with transaction.atomic():
                tool=Tool.objects.get(pk=pk)
                p=Profile.objects.get(user=request.user)
                if s<timezone.now() or e<=s or e-s>timedelta(days=7) or not opening(s) or not opening(e): raise ValidationError('Ungültiger Zeitraum: Samstag 09–12 Uhr, maximal sieben Tage.')
                if tool.blocked or (tool.electric and not p.trained) or (p.blocked_until and p.blocked_until>=timezone.localdate()): raise ValidationError('Werkzeug oder Mitglied nicht berechtigt.')
                if active().filter(tool=tool,start__lt=e,end__gt=s).exists(): raise ValidationError('Werkzeug bereits reserviert.')
                overlaps=list(active().filter(member=request.user,start__lt=e,end__gt=s))
                if any(sum(r.start<=t<r.end for r in overlaps)>=3 for t in [s]+[max(s,r.start) for r in overlaps]): raise ValidationError('Maximal drei Werkzeuge gleichzeitig.')
                Reservation.objects.create(member=request.user,tool=tool,start=s,end=e)
            return redirect('home')
        except ValidationError as exc: form.add_error(None,exc.message)
    return render(request,'loans/book.html',{'form':form,'tool':tool})
@login_required
@require_POST
@transaction.atomic
def cancel(request,pk):
    check(request.user,'Mitglied')
    r=get_object_or_404(Reservation,pk=pk,member=request.user,status='reserved')
    r.status='cancelled'; r.save(update_fields=['status']); return redirect('home')
@login_required
@require_POST
@transaction.atomic
def issue(request,pk):
    check(request.user,'Freiwillige')
    r=get_object_or_404(Reservation,pk=pk,status='reserved')
    if r.tool.blocked or (r.tool.electric and not r.member.profile.trained) or active().filter(tool=r.tool,status='issued').exists(): return HttpResponseBadRequest('Ausgabe nicht möglich')
    r.deposit=request.POST.get('deposit')=='on'; r.status='issued'; r.save(); return redirect('home')
@login_required
@require_POST
@transaction.atomic
def takeback(request,pk):
    check(request.user,'Freiwillige')
    r=get_object_or_404(Reservation,pk=pk,status='issued')
    condition=request.POST.get('condition')
    if condition not in ['ok','damaged','incomplete']: return HttpResponseBadRequest('Ungültiger Zustand')
    r.condition=condition; r.status='returned'; r.save()
    if condition!='ok': Tool.objects.filter(pk=r.tool_id).update(blocked=True)
    return redirect('home')
@login_required
@require_POST
@transaction.atomic
def release(request,pk):
    check(request.user,'Freiwillige'); Tool.objects.filter(pk=pk).update(blocked=False); return redirect('home')
@login_required
@require_POST
@transaction.atomic
def train(request,pk):
    check(request.user,'Freiwillige'); p=get_object_or_404(Profile,pk=pk,user__groups__name='Mitglied'); p.trained=True; p.save(update_fields=['trained']); return redirect('home')
