from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import User, Event


# ======================================================
# PÁGINAS PÚBLICAS
# ======================================================

def home(request):
    eventos_destaque = (
        Event.objects
        .filter(status="ativo")
        .order_by("-created_at")[:3]
    )
    return render(request, "core/home.html", {
        "eventos": eventos_destaque
    })


def eventos(request):
    lista_eventos = (
        Event.objects
        .filter(status="ativo")
        .order_by("data")
    )
    return render(request, "core/eventos.html", {
        "eventos": lista_eventos
    })


def evento_detalhe(request, id):
    evento = get_object_or_404(Event, id=id, status="ativo")
    return render(request, "core/evento_detalhe.html", {
        "evento": evento
    })


# ======================================================
# AUTENTICAÇÃO
# ======================================================

def login_view(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get("username"),
            password=request.POST.get("password"),
        )

        if user:
            login(request, user)
            return redirect("dashboard")

        return render(request, "core/login.html", {
            "error": "Usuário ou senha inválidos"
        })

    return render(request, "core/login.html")


def cadastro(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            return render(request, "core/cadastro.html", {
                "error": "Usuário já existe"
            })

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect("login")

    return render(request, "core/cadastro.html")


@login_required(login_url="login")
def dashboard(request):
    return render(request, "core/dashboard.html")


def logout_view(request):
    logout(request)
    return redirect("login")
