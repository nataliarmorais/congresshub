from django.db import models
from django.contrib.auth.models import User  # Importamos o User padrão do Django
from django.db.models.signals import post_save
from django.dispatch import receiver

# ======================================================
# 1. PERFIL DO USUÁRIO 
# ======================================================
# Substitui o User customizado para evitar conflitos de AUTH_USER_MODEL
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    cpf = models.CharField(max_length=14, unique=True, null=True, blank=True)
    telefone = models.CharField(max_length=20, null=True, blank=True)

    def __str__(self):
        return f"Perfil de {self.user.username}"

# --- SIGNALS (Automação: Cria Perfil ao criar Usuário) ---
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()


# ======================================================
# 2. EVENTO 
# ======================================================

class Event(models.Model):
    STATUS_CHOICES = [
        ('ativo', 'Ativo'),
        ('cancelado', 'Cancelado'),
        ('finalizado', 'Finalizado'),
    ]

    FORMATO_CHOICES = [
        ('presencial', 'Presencial'),
        ('online', 'Online'),
        ('hibrido', 'Híbrido'),
    ]

    nome = models.CharField(max_length=255)
    descricao = models.TextField()
    data = models.DateField()
    horario = models.TimeField(blank=True, null=True)
    local = models.CharField(max_length=255)
    venue = models.CharField(max_length=255, blank=True)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    quantidade_disponivel = models.PositiveIntegerField()
    formato = models.CharField(max_length=20, choices=FORMATO_CHOICES)
    certificado = models.BooleanField(default=True)
    imagem = models.ImageField(upload_to='eventos/', blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ativo')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.nome

    @property
    def vagas_disponiveis(self):
        # Nota: self.purchases funciona por causa do related_name no model Purchase abaixo
        vendidos = self.purchases.count()
        return max(0, self.quantidade_disponivel - vendidos)


# ======================================================
# 3. PAPÉIS NO EVENTO 
# ======================================================

class EventRole(models.Model):
    ROLE_CHOICES = [
        ('ORGANIZADOR', 'Organizador'),
        ('COORGANIZADOR', 'Co-organizador'),
    ]

    nome = models.CharField(max_length=20, choices=ROLE_CHOICES, unique=True)

    def __str__(self):
        return self.get_nome_display()


class UserEventRole(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    role = models.ForeignKey(EventRole, on_delete=models.PROTECT)
    assigned_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'event', 'role')


# ======================================================
# 4. COMPRA / INGRESSO 
# ======================================================

class Purchase(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.PROTECT, related_name='purchases')
    valor_total = models.DecimalField(max_digits=10, decimal_places=2)
    data_compra = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Compra {self.id} - {self.user.username}"


class Ticket(models.Model):
    STATUS_CHOICES = [
        ('ativo', 'Ativo'),
        ('utilizado', 'Utilizado'),
        ('cancelado', 'Cancelado'),
    ]

    purchase = models.ForeignKey(Purchase, on_delete=models.CASCADE, related_name='tickets')
    codigo = models.CharField(max_length=100, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ativo')

    def __str__(self):
        return self.codigo