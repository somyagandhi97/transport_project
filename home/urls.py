from django.urls import path
from home import views

urlpatterns = [
    path('', views.home_page, name='home_page'),
    path('login/', views.login_page, name='login'),
    path('singin/', views.singin_page, name='singin'),
    path('home/', views.home, name='home'),
    path('contact/', views.contact, name='contact'),
    path('Quote/', views.Quote, name='Quote'),
]
