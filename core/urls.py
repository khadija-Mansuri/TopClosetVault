from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('how-consignment-works/', views.consignment_guide, name='consignment_guide'),
    path('support/', views.support, name='support'),
]