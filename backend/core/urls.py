from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('cadastro/', views.cadastro, name='cadastro'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('eventos/', views.eventos, name='eventos'),
    path('evento/<int:id>/', views.evento_detalhe, name='evento_detalhe'),
    path('logout/', views.logout_view, name='logout'),
   

]
