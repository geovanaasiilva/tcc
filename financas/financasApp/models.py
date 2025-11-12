from django.db import models

class Usuario(models.Model):
    nome = models.CharField(max_length=200)
    telefone = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)

    # Exibir nome 
    def __str__(self):
        return self.nome


class Conta(models.Model):
    nome = models.CharField(max_length=200)
    saldo_inicial = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    data_criacao = models.DateTimeField(auto_now_add=True)

    # Exibir nome 
    def __str__(self):
        return self.nome


class AdminProgramador(models.Model):
    usuario = models.CharField(max_length=150)
    senha = models.CharField(max_length=128)

    def __str__(self):
        return self.usuario

class Categoria(models.Model):
    nome = models.CharField(max_length=200)
    descricao = models.TextField(blank=True, null=True)
    data_criacao = models.DateTimeField(auto_now_add=True)

    # Exibir nome 
    def __str__(self):
        return self.nome


class Lancamento(models.Model):
    tipo = models.CharField(
        max_length=10,
        choices=[('receita', 'Receita'), ('despesa', 'Despesa')]
    )
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    descricao = models.TextField(blank=True, null=True)
    data_lancamento = models.DateTimeField(auto_now_add=True)
    concluido = models.BooleanField(default=False)

    # Relações
    conta = models.ForeignKey(Conta, on_delete=models.CASCADE)
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, blank=True)

    #  tipo e valor 
    def __str__(self):
        return f"{self.tipo.capitalize()} - R${self.valor}"



