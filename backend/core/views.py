from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User


# HOME (pública)
def home(request):
    return render(request, 'core/home.html')


# LOGIN
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'core/login.html', {
                'error': 'Usuário ou senha inválidos'
            })

    return render(request, 'core/login.html')


# CADASTRO
def cadastro(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(request, 'core/cadastro.html', {
                'error': 'Usuário já existe'
            })

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('login')

    return render(request, 'core/cadastro.html')


# DASHBOARD (protegido)
@login_required(login_url='login')
def dashboard(request):
    return render(request, 'core/dashboard.html')


# EVENTOS (protegido por enquanto)
@login_required(login_url='login')
def eventos(request):
    return render(request, 'core/eventos.html')


# LOGOUT
def logout_view(request):
    logout(request)
    return redirect('login')
