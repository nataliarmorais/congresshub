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
        "o_que_encontrar": [
            "Conteúdos práticos sobre Inteligência Artificial, Cloud, Dados e Segurança Digital",
            "Painéis estratégicos com debates reais sobre inovação na saúde",
            "Casos reais e experiências aplicáveis ao mercado",
            "Especialistas compartilhando visão, desafios e soluções",
            "Networking qualificado com profissionais e empresas do setor",
            "Conexões que geram impacto além do evento",
        ],
    },

    2: {
        "id": 2,
        "titulo": "Summit de Inovação Digital em Saúde",
        "subtitulo": "Transformação digital e novas tecnologias",
        "descricao":(

        "É um encontro estratégico para quem está construindo o futuro do setor."
        "Aqui, tecnologia deixa de ser promessa e vira prática."
        "O evento reúne profissionais da saúde, especialistas em tecnologia,"
        "gestores e inovadores para discutir como Inteligência Artificial, dados, cloud computing e"
        "soluções digitais estão transformando diagnósticos, tratamentos, gestão hospitalar e a"
        "experiência do paciente."
        ),
        "data": "22–24 Abr 2026",
        "horario": "09:00 - 18:00",
        "local": "Rio de Janeiro, RJ",
        "venue": "Riocentro",
        "disponibilidade": "180 de 300 vagas",
        "preco": "R$ 799,00",
        "formato": "Presencial",
        "certificado": "Certificado incluso",
        "imagem": "core/img/healthcare-innovation-forum.png",
        "o_que_encontrar": [
            "Conteúdos práticos sobre Inovação Digital na Saúde",
            "Aplicações reais de Inteligência Artificial, Dados e Cloud Computing",
            "Debates sobre transformação digital, eficiência e cuidado centrado no paciente",
            "Especialistas compartilhando experiências, erros e acertos do mercado",
            "Painéis estratégicos sobre tecnologia, gestão e futuro da saúde",
            "Networking qualificado com profissionais, empresas e inovadores do setor",
        ],
    },

    3: {
        "id": 3,
        "titulo": "Conferência de Desenvolvimento Web",
        "subtitulo": "Aprenda as melhores práticas de desenvolvimento",
        "descricao":(

        "A Conferência de Desenvolvimento Web é um encontro para quem constrói a web de verdade."
        "Do front ao back, do código limpo à arquitetura escalável."
        "Durante o evento, você vai mergulhar em boas práticas de desenvolvimento, frameworks modernos,"
        "performance, segurança e experiências reais de mercado. Tudo apresentado por profissionais que vivem o código no dia a dia."
        ),
        "data": "10–11 Mai 2026",
        "horario": "09:00 - 18:00",
        "local": "Recife, PE",
        "venue": "Recife Expo Center",
        "disponibilidade": "180 de 300 vagas",
        "preco": "R$ 499,00",
        "formato": "Presencial",
        "certificado": "Certificado incluso",
        "imagem": "core/img/tech_recife.jpg",
        "o_que_encontrar": [
            "Boas práticas em HTML, CSS, JavaScript e frameworks modernos",
            "Conteúdos sobre Front-end, Back-end e Full Stack",
            "Arquitetura, performance e segurança em aplicações web",
            "Casos reais, desafios técnicos e soluções aplicáveis",
            "Especialistas compartilhando experiências de mercado",
            "Networking com desenvolvedores e empresas de tecnologia"
        ],
    },

    4: {
        "id": 4,
        "titulo": "Congresso Internacional de Sustentabilidade",
        "subtitulo": "O maior evento de sustentabilidade da América Latina",
        "descricao": (  
             "Um encontro que reúne líderes visionários, profissionais" 
             "dedicados e empresas comprometidas com o futuro do planeta. "
             "Durante o congresso, você mergulha em práticas reais de sustentabilidade corporativa, "
             "inovações verdes, políticas ambientais e responsabilidade social, "
             "com conteúdos práticos, debates estratégicos e experiências inspiradoras. "
             "Aqui, sustentabilidade não é discurso. É ação. É impacto. É agora."
        ),
        "data": "15–17 Jun 2026",
        "horario": "09:00 - 18:00",
        "local": "São Paulo, SP",
        "venue": "Centro de Convenções Anhembi",
        "disponibilidade": "250 de 500 vagas",
        "preco": "R$ 899,00",
        "formato": "Presencial",
        "certificado": "Certificado incluso",
        "imagem": "core/img/congresso_sustentabilidade.jpg",
        "o_que_encontrar": [
            "Palestras com especialistas em sustentabilidade",
            "Workshops práticos sobre práticas sustentáveis",
            "Painéis de discussão sobre políticas ambientais",
            "Networking com profissionais e empresas do setor",
            "Exposição de tecnologias verdes e inovações",
            "Casos de sucesso em sustentabilidade corporativa",
        ],
    },

    5: {
        "id": 5,
        "titulo": "Summit de Empreendedorismo",
        "subtitulo": "Conectando empreendedores, investidores e mentores",
        "descricao": (
        " Um evento dinâmico que reúne empreendedores visionários, investidores estratégicos e mentores experientes. "
        "Durante o summit, você terá a oportunidade de aprender com histórias reais de sucesso e fracasso, "
        "participar de workshops práticos sobre captação de recursos, marketing digital e gestão de startups, "
        "além de fazer networking com profissionais que estão moldando o futuro do empreendedorismo. "
        ),
        "data": "20–21 Abr 2026",
        "horario": "09:00 - 18:00",
        "local": "Brasília, DF",
        "venue": "Centro de Convenções de Brasília",
        "disponibilidade": "150 vagas",
        "preco": "R$ 679,00",
        "formato": "Presencial",
        "certificado": "Certificado incluso",
        "imagem": "core/img/summit_empreendedorismo.jpg",
        "o_que_encontrar": [ 
            "Palestras inspiradoras com empreendedores de sucesso",
            "Workshops práticos sobre captação de recursos e marketing digital",
            "Painéis de discussão sobre tendências do mercado",
            "Sessões de mentoria com especialistas do setor",
            "Oportunidades de networking com investidores e profissionais",
            "Exposição de startups inovadoras e soluções disruptivas",
           ],
    },

    6: {
        "id": 6,
        "titulo": "Congresso de Educação Digital",
        "subtitulo": "Transformação digital no ensino e aprendizagem moderna",
        "descricao": (
            "Um evento que reúne educadores, tecnólogos e gestores para discutir como a tecnologia"
            "está revolucionando a educação. "
            "Durante o congresso, você explorará práticas inovadoras de ensino digital,"
            "ferramentas tecnológicas para a sala de aula, e estratégias para engajamento dos alunos."
            "Com conteúdos práticos, debates estratégicos e experiências inspiradoras,"
        ),
        "data": "28–30 Abr 2026",
        "horario": "09:00 - 18:00",
        "local": "Porto Alegre, RS",
        "venue": "Centro de Eventos de Porto Alegre",
        "disponibilidade": "280 vagas",
        "preco": "R$ 499,00",
        "formato": "Presencial",
        "certificado": "Certificado incluso",
        "imagem": "core/img/congresso_educacao_digital.jpg",
        "o_que_encontrar": [
            "Palestras com especialistas em educação digital",
            "Workshops práticos sobre ferramentas tecnológicas",
            "Painéis de discussão sobre metodologias inovadoras",
            "Networking com educadores e tecnólogos",
            "Exposição de soluções educacionais digitais",
            "Casos de sucesso em transformação digital na educação",
        ],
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
