from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import UserProfile, Event, EventRole, UserEventRole, Purchase, Ticket

# ======================================================
# 1. CORREÇÃO DO USUÁRIO (USER + USERPROFILE)
# ======================================================

# Isso faz os campos CPF e Telefone aparecerem DENTRO da tela do Usuário
class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    verbose_name_plural = 'Informações Adicionais (CPF/Telefone)'

# Criamos um novo Admin de Usuário que inclui o Inline acima
class UserAdmin(BaseUserAdmin):
    inlines = (UserProfileInline,)
    # Mantemos a visualização padrão do Django (username, email, etc)
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff')

# O Pulo do Gato: Removemos o User padrão do Django e registramos o nosso turbinado
admin.site.unregister(User)
admin.site.register(User, UserAdmin)


# ======================================================
# 2. SEUS ADMINS ORIGINAIS (MANTIDOS E INTEGRADOS)
# ======================================================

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