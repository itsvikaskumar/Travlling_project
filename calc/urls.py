from django.contrib import admin
from django.urls import path
from calc import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),

    path('about/', views.about, name='about'),
    path('destination/', views.destination, name='destination'),
    path('hotel/', views.hotel, name='hotel'),
    path('blog/', views.blog, name='blog'),
    path('contact/', views.contact, name='contact'),
    path('booking/', views.booking, name='booking'),
path('payment/', views.payment, name='payment'),
]