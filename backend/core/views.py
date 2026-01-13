from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import User, Event


def home(request):
    """View para a página inicial."""
    eventos_destaque = Event.objects.filter(status='ativo').order_by('-created_at')[:3]
    return render(request, 'core/home.html', {'eventos': eventos_destaque})


def login_view(request):
    """View para login do usuário."""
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


def cadastro(request):
    """View para cadastro de novo usuário."""
    if request.method == 'POST':
        username = request.POST.get('username')

        if User.objects.filter(username=username).exists():
            return render(request, 'core/cadastro.html', {
                'error': 'Usuário já existe'
            })

        User.objects.create_user(
            username=username,
            email=request.POST.get('email'),
            password=request.POST.get('password')
        )

        return redirect('login')

    return render(request, 'core/cadastro.html')


@login_required(login_url='login')
def dashboard(request):
    """View para o dashboard do usuário."""
    return render(request, 'core/dashboard.html')


def logout_view(request):
    """View para logout do usuário."""
    logout(request)
    return redirect('home')


def eventos(request):
    """View para listar todos os eventos."""
    todos_eventos = Event.objects.filter(status='ativo').order_by('-data')
    return render(request, 'core/eventos.html', {'eventos': todos_eventos})


def evento_detalhe(request, id):
    """View para exibir detalhes de um evento específico."""
    evento = get_object_or_404(Event, id=id)
    return render(request, 'core/evento_detalhe.html', {'evento': evento})

# ========================================
# Gerenciamento de Eventos (Admin)
# ========================================

from .forms import EventForm


@login_required
def criar_evento(request):
    """View para criar um novo evento."""
    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():
            evento = form.save()
            messages.success(request, f'Evento "{evento.nome}" criado com sucesso!')
            return redirect('admin_eventos')
    else:
        form = EventForm()
    
    return render(request, 'core/criar_evento.html', {'form': form})


@login_required
def editar_evento(request, id):
    """View para editar um evento existente."""
    evento = get_object_or_404(Event, id=id)
    
    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES, instance=evento)
        if form.is_valid():
            form.save()
            messages.success(request, f'Evento "{evento.nome}" atualizado com sucesso!')
            return redirect('admin_eventos')
    else:
        form = EventForm(instance=evento)
    
    return render(request, 'core/criar_evento.html', {
        'form': form,
        'evento': evento,
        'is_edit': True
    })


@login_required
def listar_eventos_admin(request):
    """View para listar todos os eventos (administracao)."""
    eventos = Event.objects.all().order_by('-created_at')
    return render(request, 'core/admin_eventos.html', {'eventos': eventos})

