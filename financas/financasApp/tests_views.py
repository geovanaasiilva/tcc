from django.test import TestCase
from django.urls import reverse
from .models import Conta, Categoria, Lancamento


class TestViewsFinanceiro(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.conta =  Conta.objects.create(nome="Banco Inter", saldo_inicial=200)
        cls.categoria = Categoria.objects.create(nome="Alimentação")

        cls.lancamento = Lancamento.objects.create(
            tipo="despesa",
            valor=100,
            conta=cls.conta,
            categoria=cls.categoria
        )

    def test_listar_contas(self):
        url = reverse('listar_contas')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/conta_list.html')
        self.assertIn('minhas_contas', response.context)
        self.assertContains(response, 'Banco Inter')

    def test_criar_conta(self):
        url = reverse('criar_conta')
        dados = {'nome': 'Nubank', 'saldo_inicial': 500}
        self.client.post(url, data=dados)
        self.assertTrue(Conta.objects.filter(nome='Nubank').exists())

    def test_editar_conta(self):
        url = reverse('editar_conta', args=[self.conta.id])
        dados = {'nome': 'Banco Inter Editado', 'saldo_inicial': 200}
        self.client.post(url, data=dados)
        self.conta.refresh_from_db()
        self.assertEqual(self.conta.nome, 'Banco Inter Editado')

    def test_excluir_conta(self):
        url = reverse('excluir_conta', args=[self.conta.id])
        self.client.post(url)
        self.assertFalse(Conta.objects.filter(id=self.conta.id).exists())

    def test_listar_categorias(self):
        url = reverse('listar_categorias')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/categoria_list.html')
        self.assertIn('minhas_categorias', response.context)
        self.assertContains(response, "Alimentação")

    def test_criar_categoria(self):
        url = reverse('criar_categoria')
        dados = {'nome': 'Transporte'}
        self.client.post(url, data=dados)
        self.assertTrue(Categoria.objects.filter(nome='Transporte').exists())

    def test_editar_categoria(self):
        url = reverse('editar_categoria', args=[self.categoria.id])
        dados = {'nome': 'Alimentação Atualizada'}
        self.client.post(url, data=dados)
        self.categoria.refresh_from_db()
        self.assertEqual(self.categoria.nome, 'Alimentação Atualizada')

    def test_excluir_categoria(self):
        url = reverse('excluir_categoria', args=[self.categoria.id])
        self.client.post(url)
        self.assertFalse(Categoria.objects.filter(id=self.categoria.id).exists())


    def test_listar_lancamentos(self):
        url = reverse('listar_lancamentos')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/lancamento_list.html')
        self.assertIn('meus_lancamentos', response.context)
        self.assertContains(response, "100")

    def test_criar_lancamento(self):
        url = reverse('criar_lancamento')
        dados = {
            'tipo': 'receita',
            'valor': 300,
            'conta': self.conta.id,
            'categoria': self.categoria.id,
        }
        self.client.post(url, data=dados)
        self.assertTrue(Lancamento.objects.filter(valor=300).exists())

    def test_editar_lancamento(self):
        url = reverse('editar_lancamento', args=[self.lancamento.id])
        dados = {
            'tipo': 'despesa',
            'valor': 150,
            'conta': self.conta.id,
            'categoria': self.categoria.id,
        }
        self.client.post(url, data=dados)
        self.lancamento.refresh_from_db()
        self.assertEqual(self.lancamento.valor, 150)
