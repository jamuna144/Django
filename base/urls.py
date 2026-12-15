from django.urls import path
from . import views


urlpatterns = [
    path('index/', views.index, name='index'),
    path('contact_us/', views.contact_us, name='contact_us'),
    path('about_us/', views.about_us, name='about_us'),
    path('home/', views.home, name='home'),
    path('task/', views.list, name='task'),
]