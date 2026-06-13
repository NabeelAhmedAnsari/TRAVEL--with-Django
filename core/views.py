from django.shortcuts import render

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Inquiry

def home(request):
    return render(request, 'core/index.html')

def destination(request):
    return render(request, 'core/Destination.html')

def packages(request):
    return render(request, 'core/packages.html')

def package_details(request):
    return render(request, 'core/package-details.html')

def Gallery(request):
    return render(request, 'core/Gallery.html')

def contact(request):
    if request.method == 'POST':
        Inquiry.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            destination=request.POST.get('destination'),
            travelers=request.POST.get('travelers', 1),
            budget=request.POST.get('budget'),
            travel_dates=request.POST.get('dates'),
            message=request.POST.get('message'),
        )
        messages.success(request, 'Your inquiry has been sent! We will contact you shortly.')
        return redirect('contact')
    return render(request, 'core/contact.html')

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid email or password.')
    return render(request, 'core/login.html')

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created! Please log in.')
            return redirect('login')
    return render(request, 'core/login.html')

def logout_view(request):
    logout(request)
    return redirect('home')
