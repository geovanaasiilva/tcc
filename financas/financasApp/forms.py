from django import forms
from .models import Conta, Categoria, Lancamento

class ContaForm(forms.ModelForm):
    class Meta:
        model = Conta
        fields = ['nome', 'saldo_inicial']


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nome', 'descricao']


class LancamentoForm(forms.ModelForm):
    class Meta:
        model = Lancamento
        fields = ['tipo', 'valor', 'descricao', 'conta', 'categoria']
