from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model

User = get_user_model()

def cadastro(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if not username or not email or not password:
            return render(request, "core/cadastro.html", {
                "error": "Preencha todos os campos"
            })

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
