from django.db import models
from django.contrib.auth.models import AbstractUser


# ======================================================
# USUÁRIO (LOGIN POR EMAIL)
# ======================================================

class User(AbstractUser):
    email = models.EmailField(
        unique=True,
        verbose_name='E-mail'
    )
    cpf = models.CharField(max_length=14, blank=True, default='')
    telefone = models.CharField(max_length=20, blank=True, default='')

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    class Meta:
        verbose_name = 'Usuário'
        verbose_name_plural = 'Usuários'

    def __str__(self):
        return self.email


# ======================================================
# EVENTO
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
        vendidos = self.purchases.count()
        return max(0, self.quantidade_disponivel - vendidos)


# ======================================================
# PAPÉIS NO EVENTO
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
# COMPRA / INGRESSO
# ======================================================

class Purchase(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.PROTECT, related_name='purchases')
    valor_total = models.DecimalField(max_digits=10, decimal_places=2)
    data_compra = models.DateTimeField(auto_now_add=True)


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
