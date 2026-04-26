from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Booking



def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def destination(request):
    return render(request, 'destination.html')


def hotel(request):
    return render(request, 'hotel.html')


def blog(request):
    return render(request, 'blog.html')


def blog_single(request):
    return render(request, 'blog-single.html')


def contact(request):
    return render(request, 'contact.html')


# ✅ REGISTER
def register(request):
    if request.method == 'POST':
        first_name = request.POST.get('FirstName')
        last_name = request.POST.get('LastName')
        username = request.POST.get('UserName')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            messages.error(request, "Passwords not match")
            return redirect('register')

        User.objects.create_user(
            username=username,
            password=password1,
            email=email,
            first_name=first_name,
            last_name=last_name
        )

        return redirect('login')

    return render(request, 'register.html')


# ✅ BOOKING (SAVE DATA TO POSTGRESQL + REDIRECT)
def booking(request):
    if request.method == "POST":
        name = request.POST.get('name')
        destination = request.POST.get('destination')
        date = request.POST.get('date')
        persons = request.POST.get('persons')
        phone = request.POST.get('phone')

        Booking.objects.create(
            name=name,
            destination=destination,
            date=date,
            persons=persons,
            phone=phone
        )

        return redirect('payment')

    return render(request, 'booking.html')


# ✅ PAYMENT PAGE
def payment(request):
    return render(request, 'payment.html')