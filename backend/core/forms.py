from django import forms
from django.contrib.auth.models import User
from .models import Event

# ======================================================
# FORMULÁRIO DE CADASTRO (FALTAVA ESSE)
# ======================================================

class CadastroForm(forms.Form):
    username = forms.CharField(
        label="Nome de Usuário",
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-blue-900 outline-none',
            'placeholder': 'Ex: joaosilva'
        })
    )
    email = forms.EmailField(
        label="E-mail",
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-blue-900 outline-none',
            'placeholder': 'seu@email.com'
        })
    )
    password = forms.CharField(
        label="Senha",
        widget=forms.PasswordInput(attrs={
            'class': 'w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-blue-900 outline-none',
            'placeholder': '••••••••'
        }),
        required=True
    )
    confirm_password = forms.CharField(
        label="Confirmar Senha",
        widget=forms.PasswordInput(attrs={
            'class': 'w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-blue-900 outline-none',
            'placeholder': 'Repita a senha'
        }),
        required=True
    )
    
    # Adicionamos estes campos para não dar erro de validação, 
    # mas o salvamento real é feito manualmente na view.py
    cpf = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'hidden'}))
    telefone = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'hidden'}))

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("Este nome de usuário já está em uso.")
        return username

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Este e-mail já está cadastrado.")
        return email

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password and password != confirm_password:
            self.add_error('confirm_password', "As senhas não conferem.")
            
        return cleaned_data


# ======================================================
# FORMULÁRIO DE EVENTOS (O QUE VOCÊ JÁ TINHA)
# ======================================================

class EventForm(forms.ModelForm):
    """Formulário para cadastro/edição de eventos"""
    
    class Meta:
        model = Event
        fields = [
            'nome', 'descricao', 'data', 'horario', 'local', 'venue',
            'preco', 'quantidade_disponivel', 'formato', 'certificado',
            'imagem', 'status'
        ]
        widgets = {
            'nome': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nome do evento'
            }),
            'descricao': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Descrição completa do evento',
                'rows': 5
            }),
            'data': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'horario': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time'
            }),
            'local': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Cidade, Estado'
            }),
            'venue': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nome do local do evento'
            }),
            'preco': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01'
            }),
            'quantidade_disponivel': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Número de vagas'
            }),
            'formato': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Presencial, Online, Híbrido'
            }),
            'certificado': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
            'imagem': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'core/img/nome_imagem.jpg'
            }),
            'status': forms.Select(attrs={
                'class': 'form-control'
            }),
        }
        labels = {
            'nome': 'Nome do Evento',
            'descricao': 'Descrição',
            'data': 'Data',
            'horario': 'Horário',
            'local': 'Local (Cidade)',
            'venue': 'Local (Endereço/Nome)',
            'preco': 'Preço (R$)',
            'quantidade_disponivel': 'Quantidade de Vagas',
            'formato': 'Formato',
            'certificado': 'Oferece Certificado',
            'imagem': 'Caminho da Imagem',
            'status': 'Status',
        }