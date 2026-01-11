from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User


# ======================================================
# DADOS DOS EVENTOS (FONTE ÚNICA DA VERDADE)
# ======================================================

EVENTOS = {
    1: {
        "id": 1,
        "titulo": "Congresso Internacional de Tecnologia",
        "subtitulo": "O maior evento de tecnologia da América Latina",
        "descricao": (
            "Um encontro que reúne mentes inquietas, profissionais visionários e empresas que estão moldando o amanhã. "
            "Durante o congresso, você mergulha em tendências reais de Inteligência Artificial, Cloud, "
            "Desenvolvimento de Software, Dados e Segurança Digital, com conteúdos práticos, "
            "debates estratégicos e experiências imersivas. "
            "Aqui, tecnologia não é discurso. É prática. É impacto. É agora."
        ),
        "data": "15–17 Mar 2026",
        "horario": "09:00 - 18:00",
        "local": "São Paulo, SP",
        "venue": "Centro de Convenções Anhembi",
        "disponibilidade": "250 de 500 vagas",
        "preco": "R$ 899,00",
        "formato": "Presencial",
        "certificado": "Certificado incluso",
        "imagem": "core/img/congresso_internacional.jpg",
        "o_que_encontrar": [],
    },

    2: {
        "id": 2,
        "titulo": "Summit de Inovação Digital em Saúde",
        "subtitulo": "Transformação digital e novas tecnologias",
        "descricao": "",
        "data": "22–24 Abr 2026",
        "horario": "09:00 - 18:00",
        "local": "Rio de Janeiro, RJ",
        "venue": "Riocentro",
        "disponibilidade": "180 de 300 vagas",
        "preco": "R$ 799,00",
        "formato": "Presencial",
        "certificado": "Certificado incluso",
        "imagem": "core/img/healthcare-innovation-forum.png",
        "o_que_encontrar": [],
    },

    3: {
        "id": 3,
        "titulo": "Conferência de Desenvolvimento Web",
        "subtitulo": "Aprenda as melhores práticas de desenvolvimento",
        "descricao": "",
        "data": "10–11 Mai 2026",
        "horario": "09:00 - 18:00",
        "local": "Recife, PE",
        "venue": "Recife Expo Center",
        "disponibilidade": "180 de 300 vagas",
        "preco": "R$ 499,00",
        "formato": "Presencial",
        "certificado": "Certificado incluso",
        "imagem": "core/img/tech_recife.jpg",
        "o_que_encontrar": [],
    },

    4: {
        "id": 4,
        "titulo": "Congresso Internacional de Sustentabilidade",
        "subtitulo": "O maior evento de sustentabilidade da América Latina",
        "descricao": "",
        "data": "15–17 Jun 2026",
        "horario": "09:00 - 18:00",
        "local": "São Paulo, SP",
        "venue": "Centro de Convenções Anhembi",
        "disponibilidade": "250 de 500 vagas",
        "preco": "R$ 899,00",
        "formato": "Presencial",
        "certificado": "Certificado incluso",
        "imagem": "core/img/congresso_sustentabilidade.jpg",
        "o_que_encontrar": [],
    },

    5: {
        "id": 5,
        "titulo": "Summit de Empreendedorismo",
        "subtitulo": "Conectando empreendedores, investidores e mentores",
        "descricao": "",
        "data": "20–21 Abr 2026",
        "horario": "09:00 - 18:00",
        "local": "Brasília, DF",
        "venue": "Centro de Convenções de Brasília",
        "disponibilidade": "150 vagas",
        "preco": "R$ 679,00",
        "formato": "Presencial",
        "certificado": "Certificado incluso",
        "imagem": "core/img/summit_empreendedorismo.jpg",
        "o_que_encontrar": [],
    },

    6: {
        "id": 6,
        "titulo": "Congresso de Educação Digital",
        "subtitulo": "Transformação digital no ensino e aprendizagem moderna",
        "descricao": "",
        "data": "28–30 Abr 2026",
        "horario": "09:00 - 18:00",
        "local": "Porto Alegre, RS",
        "venue": "Centro de Eventos de Porto Alegre",
        "disponibilidade": "280 vagas",
        "preco": "R$ 499,00",
        "formato": "Presencial",
        "certificado": "Certificado incluso",
        "imagem": "core/img/congresso_educacao_digital.jpg",
        "o_que_encontrar": [],
    },
}


# ======================================================
# PÁGINAS PÚBLICAS
# ======================================================

def home(request):
    """
    Home pública (hero + destaques + carrossel)
    """
    eventos_lista = list(EVENTOS.values())
    eventos_destaque = eventos_lista[:3]  # 🔥 APENAS 3 AQUI

    return render(request, 'core/home.html', {
        'eventos': eventos_lista,              # se a home usar em outras partes
        'eventos_destaque': eventos_destaque   # USADO EM "Eventos em destaque"
    })


def eventos(request):
    """
    Listagem completa de eventos
    """
    return render(request, 'core/eventos.html', {
        'eventos': EVENTOS.values()
    })


def evento_detalhe(request, id):
    """
    Página de detalhe do evento
    """
    evento = EVENTOS.get(id)

    if not evento:
        return redirect('eventos')

    return render(request, 'core/evento_detalhe.html', {
        'evento': evento
    })


# ======================================================
# AUTENTICAÇÃO
# ======================================================

def login_view(request):
    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )

        if user:
            login(request, user)
            return redirect('dashboard')

        return render(request, 'core/login.html', {
            'error': 'Usuário ou senha inválidos'
        })

    return render(request, 'core/login.html')


def cadastro(request):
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
    return render(request, 'core/dashboard.html')


def logout_view(request):
    logout(request)
    return redirect('login')
