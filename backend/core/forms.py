from django import forms
from .models import Event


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
