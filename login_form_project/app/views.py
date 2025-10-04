from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import ContactForm   # ✅ make sure this file exists

# 🏠 Home View (for the root URL '/')
def home_view(request):
    return render(request, 'home.html')

# 🔐 Login View
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('contact')
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'login.html')

# ✉️ Contact Form View (Protected)
@login_required
def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'contact_success.html')
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form': form})

# 🚪 Logout View
def logout_view(request):
    logout(request)
    return redirect('login')
