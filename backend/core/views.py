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

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect(request.GET.get("next", "home"))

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

        if User.objects.filter(email=email).exists():
            return render(request, "core/cadastro.html", {
                "error": "E-mail já cadastrado"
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
    MVP:
    Qualquer usuário logado pode acessar o painel de organizador.
    Regras de papel (ORGANIZADOR) podem ser aplicadas depois.
    """
    context = {
        "kpis": {
            "inscritos": 346,
            "receita": "R$ 180.643",
            "conversao": "43%",
        },
        "eventos": Event.objects.filter(status="ativo")
    }

    return render(request, "organizadores/organizador.html", context)


@login_required(login_url="login")
def criar_evento(request):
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
# CARRINHO (SESSION)
# ======================================================

def add_to_cart(request, event_id):
    if request.method != "POST":
        return redirect("eventos")

    evento = get_object_or_404(Event, id=event_id)

    cart = request.session.get("cart", {})
    event_id = str(evento.id)

    if event_id in cart:
        cart[event_id]["quantidade"] += 1
        cart[event_id]["subtotal"] += float(evento.preco)
    else:
        cart[event_id] = {
            "nome": evento.nome,
            "preco": float(evento.preco),
            "quantidade": 1,
            "subtotal": float(evento.preco),
        }

    request.session["cart"] = cart
    request.session.modified = True

    return redirect(f"/eventos/{evento.id}/?added=1")


def decrease_quantity(request, event_id):
    cart = request.session.get("cart", {})
    event_id = str(event_id)

    if event_id in cart:
        cart[event_id]["quantidade"] -= 1
        cart[event_id]["subtotal"] -= cart[event_id]["preco"]

        if cart[event_id]["quantidade"] <= 0:
            del cart[event_id]

    request.session["cart"] = cart
    request.session.modified = True

    return redirect("carrinho")


def remove_from_cart(request, event_id):
    cart = request.session.get("cart", {})
    event_id = str(event_id)

    if event_id in cart:
        del cart[event_id]

    request.session["cart"] = cart
    request.session.modified = True

    return redirect("carrinho")


def carrinho(request):
    cart = request.session.get("cart", {})
    total = sum(item["subtotal"] for item in cart.values())

    return render(request, "core/carrinho.html", {
        "cart": cart,
        "total": total
    })


# ======================================================
# CHECKOUT
# ======================================================

@login_required(login_url="login")
def checkout(request):
    cart = request.session.get("cart", {})

    if not cart:
        return redirect("carrinho")

    request.session["cart"] = {}
    request.session.modified = True

    return render(request, "core/checkout_success.html")
