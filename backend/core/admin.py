from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Event, EventRole, UserEventRole, Purchase, Ticket


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    """Admin customizado para o modelo User"""
    fieldsets = UserAdmin.fieldsets + (
        ('Informações Adicionais', {'fields': ('cpf', 'telefone')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informações Adicionais', {'fields': ('cpf', 'telefone')}),
    )
    list_display = ['username', 'email', 'cpf', 'is_staff', 'is_active']


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    """Admin para eventos"""
    list_display = ['nome', 'data', 'horario', 'local', 'formato', 'preco', 'status']
    list_filter = ['status', 'formato', 'data']
    search_fields = ['nome', 'descricao', 'local']
    date_hierarchy = 'data'
    ordering = ['-created_at']


@admin.register(EventRole)
class EventRoleAdmin(admin.ModelAdmin):
    """Admin para papéis de eventos"""
    list_display = ['nome']


@admin.register(UserEventRole)
class UserEventRoleAdmin(admin.ModelAdmin):
    """Admin para relacionamento usuário-evento-papel"""
    list_display = ['user', 'event', 'role', 'assigned_at']
    list_filter = ['role', 'assigned_at']
    search_fields = ['user__username', 'event__nome']


@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    """Admin para compras"""
    list_display = ['id', 'user', 'event', 'valor_total', 'data_compra']
    list_filter = ['data_compra']
    search_fields = ['user__username', 'event__nome']
    date_hierarchy = 'data_compra'


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    """Admin para ingressos"""
    list_display = ['codigo', 'purchase', 'status']
    list_filter = ['status']
    search_fields = ['codigo']


