from django.urls import path
from . import views

urlpatterns = [
    # ======================
    # PÁGINAS PÚBLICAS
    # ======================
    path('', views.home, name='home'),
    path('eventos/', views.eventos, name='eventos'),
    path('eventos/<int:id>/', views.evento_detalhe, name='evento_detalhe'),

    # ======================
    # AUTENTICAÇÃO (CUSTOM)
    # ======================
    path('login/', views.login_view, name='login'),
    path('cadastro/', views.cadastro, name='cadastro'),
    path('logout/', views.logout_view, name='logout'),

    # ======================
    # ÁREA LOGADA / ORGANIZADORES
    # ======================
    path('organizadores/', views.organizadores, name='organizadores'),
    path('organizadores/criar-evento/', views.criar_evento, name='criar_evento'),

    # ======================
    # CARRINHO
    # ======================
    path('carrinho/', views.carrinho, name='carrinho'),
]
