from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from .models import Destination


# =====================
# HOME
# =====================
def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def destination(request):
    data = Destination.objects.all()
    return render(request, 'destination.html', {'data': data})


def hotel(request):
    return render(request, 'hotel.html')


def blog(request):
    return render(request, 'blog.html')


def blog_single(request):
    return render(request, 'blog-single.html')


# =====================
# CONTACT
# =====================
def contact(request):
    if request.method == "POST":
        message_name = request.POST.get('message-name')
        message_email = request.POST.get('message-email')
        message = request.POST.get('message')

        send_mail(
            message_name,
            message,
            'vikassinghrajput264@gmail.com',
            ['vikassinghrajput264@gmail.com'],
            fail_silently=False,
        )

        return render(request, 'contact.html', {
            'message_name': message_name
        })

    return render(request, 'contact.html')


# =====================
# REGISTER
# =====================
def register(request):
    if request.method == 'POST':
        first_name = request.POST.get('FirstName')
        last_name = request.POST.get('LastName')
        username = request.POST.get('UserName')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 == password2:
            if User.objects.filter(username=username).exists():
                messages.error(request, 'Username already exists')
                return redirect('register')

            elif User.objects.filter(email=email).exists():
                messages.error(request, 'Email already exists')
                return redirect('register')

            else:
                User.objects.create_user(
                    username=username,
                    password=password1,
                    email=email,
                    first_name=first_name,
                    last_name=last_name
                )

                messages.success(request, 'Registered successfully')
                return redirect('login')

        else:
            messages.error(request, 'Passwords do not match')
            return redirect('register')

    return render(request, 'register.html')


# =====================
# LOGIN
# =====================
def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password')
            return redirect('login')

    return render(request, 'login.html')


# =====================
# LOGOUT
# =====================
def logout_user(request):
    logout(request)
    return redirect('login')


# =====================
# ✅ BOOKING (MISSING FIX)
# =====================
def booking(request):
    if request.method == "POST":
        name = request.POST.get('name')
        people = request.POST.get('people')

        try:
            people = int(people)
        except:
            people = 1

        total_price = people * 5000

        # session store
        request.session['name'] = name
        request.session['amount'] = total_price

        return redirect('payment')

    return render(request, 'booking.html')

def payment(request):
    if request.method == "POST":
        name = request.session.get('name')
        amount = request.session.get('amount')

        messages.success(request, "Payment successful!")
        return redirect('home')

    return render(request, 'payment.html')