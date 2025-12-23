from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import *

def registerPage(request):
    if request.method == 'POST':
        regi_form = userForm(request.POST)
        if regi_form.is_valid():
            regi_form.save()
            messages.success(request, 'Register Successfully')
            return redirect('login')
        else:
            messages.warning(request, 'Username or Email Exists')
            return redirect('register')
    else:
        regi_form = userForm()
    context = {
        'form': regi_form
    }
    return render(request, 'auth/register.html', context)

def loginPage(request):
    if request.method == 'POST':
        login_form = AuthenticationForm(request, data=request.POST)
        if login_form.is_valid():
            user = login_form.get_user()
            login(request, user)
            messages.success(request, 'Login Successfully')
            return redirect('dashboard')
    else:
        login_form = AuthenticationForm()
    context = {
        'form': login_form,
    }
    return render(request, 'auth/login.html', context)

@login_required
def dashboardPage(request):
    
    
    return render(request, 'auth/dashboard.html')

def logoutPage(request):
    logout(request)
    messages.success(request, 'Logout Successfully')
    return redirect('login')