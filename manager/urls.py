from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('destination/', views.destination, name='destination'),
    path('hotel/', views.hotel, name='hotel'),
    path('blog/', views.blog, name='blog'),
    path('contact/', views.contact, name='contact'),
    path('blog-single/', views.blog_single, name='blog-single'),
    path('booking/', views.booking, name='booking'),
path('payment/', views.payment, name='payment'),
]