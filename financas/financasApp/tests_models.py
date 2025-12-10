from django.test import TestCase
from django.core.exceptions import ValidationError
from financasApp.models import Usuario, Conta, AdminProgramador, Categoria, Lancamento


class TestModelsFinanceiro(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.usuario = Usuario.objects.create(
            nome="João da Silva",
            telefone="1199999-0000",
            email="joao@email.com"
        )

        cls.conta = Conta.objects.create(
            nome="Banco Inter",
            saldo_inicial=500.00
        )

        cls.categoria = Categoria.objects.create(
            nome="Alimentação",
            descricao="Gastos com comida"
        )

    # --------------------------
    # TESTES DO MODEL Usuario
    # --------------------------
    def test_usuario_criado_corretamente(self):
        usuario = Usuario.objects.get(id=self.usuario.id)
        self.assertEqual(usuario.nome, "João da Silva")
        self.assertEqual(usuario.telefone, "1199999-0000")
        self.assertIsNotNone(usuario.data_cadastro)
        self.assertEqual(str(usuario), "João da Silva")

    # --------------------------
    # TESTES DO MODEL Conta
    # --------------------------
    def test_conta_criada_com_valores_padrao(self):
        conta = Conta.objects.get(id=self.conta.id)
        self.assertEqual(conta.nome, "Banco Inter")
        self.assertEqual(conta.saldo_inicial, 500.00)
        self.assertIsNotNone(conta.data_criacao)
        self.assertEqual(str(conta), "Banco Inter")

    def test_conta_saldo_padrao(self):
        conta = Conta.objects.create(nome="Carteira")
        self.assertEqual(conta.saldo_inicial, 0.00)

    # --------------------------
    # TESTES DO MODEL Categoria
    # --------------------------
    def test_categoria_criada_corretamente(self):
        categoria = Categoria.objects.get(id=self.categoria.id)
        self.assertEqual(categoria.nome, "Alimentação")
        self.assertEqual(categoria.descricao, "Gastos com comida")
        self.assertIsNotNone(categoria.data_criacao)
        self.assertEqual(str(categoria), "Alimentação")

    # --------------------------
    # TESTES DO MODEL AdminProgramador
    # --------------------------
    def test_admin_programador_str(self):
        admin = AdminProgramador.objects.create(
            usuario="admin",
            senha="123456"
        )
        self.assertEqual(str(admin), "admin")

    # --------------------------
    # TESTES DO MODEL Lancamento
    # --------------------------
    def test_lancamento_criado_com_sucesso(self):
        lanc = Lancamento.objects.create(
            tipo="despesa",
            valor=120.50,
            descricao="Supermercado",
            conta=self.conta,
            categoria=self.categoria
        )

        self.assertEqual(lanc.tipo, "despesa")
        self.assertEqual(lanc.valor, 120.50)
        self.assertFalse(lanc.concluido)  # valor padrão
        self.assertIsNotNone(lanc.data_lancamento)
        self.assertEqual(str(lanc), "Despesa - R$120.50")

    def test_lancamento_tipo_invalido(self):
        lanc = Lancamento(
            tipo="invalido",
            valor=100,
            conta=self.conta
        )
        with self.assertRaises(ValidationError):
            lanc.full_clean()

    def test_lancamento_valor_negativo(self):
        lanc = Lancamento(
            tipo="despesa",
            valor=-10,
            conta=self.conta
        )
        with self.assertRaises(ValidationError):
            lanc.full_clean()

    def test_lancamento_requer_conta(self):
        lanc = Lancamento(
            tipo="receita",
            valor=50
        )
        with self.assertRaises(Exception):
            lanc.save()

    def test_lancamento_categoria_pode_ser_nula(self):
        lanc = Lancamento.objects.create(
            tipo="receita",
            valor=200,
            conta=self.conta,
            categoria=None
        )
        self.assertIsNone(lanc.category)



   