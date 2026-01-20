from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .models import User, Event, UserEventRole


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
        username = request.POST.get("username")  # email ou username
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("organizadores")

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


def logout_view(request):
    logout(request)
    return redirect("login")


# ======================================================
# ÁREA LOGADA — ORGANIZADOR
# ======================================================

@login_required(login_url="login")
def organizadores(request):
    """
    Painel do ORGANIZADOR
    Só entra quem tem EventRole = ORGANIZADOR
    """

    is_organizador = UserEventRole.objects.filter(
        user=request.user,
        role__nome="ORGANIZADOR"
    ).exists()

    if not is_organizador:
        return redirect("home")

    # 🔹 DADOS MOCKADOS (painel)
    context = {
        "kpis": {
            "inscritos": 346,
            "receita": "R$ 180.643",
            "conversao": "43%",
        },
        "eventos": [
            {
                "titulo": "Congresso Internacional de Tecnologia",
                "status": "Ativo",
                "data": "15–17 Mar 2025",
                "local": "São Paulo, SP",
                "inscritos": "245/500",
                "receita": "R$ 146.755,00",
                "ocupacao": "49%",
            },
            {
                "titulo": "Workshop de UX Design",
                "status": "Ativo",
                "data": "28 Mar 2025",
                "local": "Online",
                "inscritos": "89/100",
                "receita": "R$ 26.700,00",
                "ocupacao": "89%",
            },
            {
                "titulo": "Seminário de Inovação",
                "status": "Rascunho",
                "data": "10 Abr 2025",
                "local": "Rio de Janeiro, RJ",
                "inscritos": "12/200",
                "receita": "R$ 7.188,00",
                "ocupacao": "6%",
            },
        ]
    }

    return render(request, "organizadores/organizador.html", context)


@login_required(login_url="login")
def criar_evento(request):
    """
    Criar novo evento (somente ORGANIZADOR)
    """

    is_organizador = UserEventRole.objects.filter(
        user=request.user,
        role__nome="ORGANIZADOR"
    ).exists()

    if not is_organizador:
        return redirect("home")

    if request.method == "POST":
        nome = request.POST.get("nome")
        descricao = request.POST.get("descricao")
        data = request.POST.get("data")
        horario = request.POST.get("horario")
        local = request.POST.get("local")
        venue = request.POST.get("venue")
        preco = request.POST.get("preco")
        quantidade = request.POST.get("quantidade")

        Event.objects.create(
            nome=nome,
            descricao=descricao,
            data=data,
            horario=horario or None,
            local=local,
            venue=venue,
            preco=preco,
            quantidade_disponivel=quantidade,
            status="ativo",
        )

        return redirect("organizadores")

    return render(request, "organizadores/criar_evento.html")


# ======================================================
# OUTRAS ÁREAS LOGADAS
# ======================================================

@login_required(login_url="login")
def carrinho(request):
    return render(request, "core/carrinho.html")
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .models import User, Event, UserEventRole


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
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("organizadores")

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


def logout_view(request):
    logout(request)
    return redirect("login")


# ======================================================
# ÁREA LOGADA — ORGANIZADOR
# ======================================================

@login_required(login_url="login")
def organizadores(request):
    is_organizador = UserEventRole.objects.filter(
        user=request.user,
        role__nome="ORGANIZADOR"
    ).exists()

    if not is_organizador:
        return redirect("home")

    context = {
        "kpis": {
            "inscritos": 346,
            "receita": "R$ 180.643",
            "conversao": "43%",
        },
        "eventos": []
    }

    return render(request, "organizadores/organizador.html", context)


@login_required(login_url="login")
def criar_evento(request):
    is_organizador = UserEventRole.objects.filter(
        user=request.user,
        role__nome="ORGANIZADOR"
    ).exists()

    if not is_organizador:
        return redirect("home")

    if request.method == "POST":
        Event.objects.create(
            nome=request.POST.get("nome"),
            descricao=request.POST.get("descricao"),
            data=request.POST.get("data"),
            horario=request.POST.get("horario") or None,
            local=request.POST.get("local"),
            venue=request.POST.get("venue"),
            preco=request.POST.get("preco"),
            quantidade_disponivel=request.POST.get("quantidade"),
            status="ativo",
        )
        return redirect("organizadores")

    return render(request, "organizadores/criar_evento.html")


# ======================================================
# OUTRAS ÁREAS LOGADAS
# ======================================================

@login_required(login_url="login")
def carrinho(request):
    return render(request, "core/carrinho.html")
