from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Payment


# =====================
# LOGIN VIEW
# =====================
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome {username}!")
            return redirect('home')
        else:
            messages.error(request, "Invalid credentials")

    return render(request, 'login.html')


# =====================
# LOGOUT VIEW
# =====================
def user_logout(request):
    logout(request)
    messages.success(request, "Logged out successfully")
    return redirect('login')


# =====================
# BOOKING VIEW
# =====================
def booking(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        place = request.POST.get('place')
        date = request.POST.get('date')
        people = request.POST.get('people')

        try:
            people = int(people)
        except:
            people = 1

        total_price = people * 5000

        # ❗ MUST SAVE ALL DATA
        request.session['name'] = name
        request.session['email'] = email
        request.session['amount'] = total_price

        return redirect('payment')

    return render(request, 'booking.html')

# =====================
# PAYMENT VIEW (FINAL FIX)
# =====================
def payment(request):
    name = request.session.get('name')
    amount = request.session.get('amount')

    # ❗ SAFETY CHECK (IMPORTANT)
    if not name:
        name = request.user.username if request.user.is_authenticated else "Guest"

    if not amount:
        amount = 5000

    if request.method == "POST":
        method = request.POST.get('method')
        details = request.POST.get('details')

        Payment.objects.create(
            name=name,
            method=method,
            details=details,
            amount=amount
        )

        messages.success(request, "Payment successful!")
        return redirect('home')

    return render(request, 'payment.html', {
        'name': name,
        'amount': amount
    })