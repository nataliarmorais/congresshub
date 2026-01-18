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
    # AUTENTICAÇÃO
    # ======================
    path('login/', views.login_view, name='login'),
    path('cadastro/', views.cadastro, name='cadastro'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
]
