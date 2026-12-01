from django.urls import path
from django.contrib.auth import views as auth
from loans import views as v
urlpatterns=[path('',v.home,name='home'),path('login/',auth.LoginView.as_view(template_name='loans/login.html')),path('logout/',auth.LogoutView.as_view()),path('book/<int:pk>/',v.book,name='book'),path('cancel/<int:pk>/',v.cancel,name='cancel'),path('issue/<int:pk>/',v.issue,name='issue'),path('return/<int:pk>/',v.takeback,name='return'),path('release/<int:pk>/',v.release,name='release'),path('train/<int:pk>/',v.train,name='train')]

