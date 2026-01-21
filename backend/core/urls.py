from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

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
    # RESET DE SENHA (DJANGO AUTH)
    # ======================
    path(
        'senha/reset/',
        auth_views.PasswordResetView.as_view(
            template_name='core/reset_email.html'
        ),
        name='password_reset'
    ),
    path(
        'senha/reset/enviado/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='core/reset_feito.html'
        ),
        name='password_reset_done'
    ),
    path(
        'senha/reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='core/reset_confirmado.html'
        ),
        name='password_reset_confirm'
    ),
    path(
        'senha/reset/concluido/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='core/reset_concluido.html'
        ),
        name='password_reset_complete'
    ),

    # ======================
    # ÁREA LOGADA / ORGANIZADORES
    # ======================
    path('organizadores/', views.organizadores, name='organizadores'),
    path('organizadores/criar-evento/', views.criar_evento, name='criar_evento'),

    # ======================
    # CARRINHO
    # ======================
    path('carrinho/', views.carrinho, name='carrinho'),
    
    path(
    "carrinho/remover/<int:event_id>/",
    views.remove_from_cart,
    name="remove_from_cart"
),
]
