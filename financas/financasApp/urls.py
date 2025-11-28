
from django.urls import path
from . import views

urlpatterns = [
    path('contas/', views.listar_contas, name='listar_contas'),
    path('contas/nova/', views.criar_conta, name='criar_conta'),
    path('contas/editar/<int:id>/', views.editar_conta, name='editar_conta'),
    path('contas/excluir/<int:id>/', views.excluir_conta, name='excluir_conta'),

    path('categorias/', views.listar_categorias, name='listar_categorias'),
    path('categorias/nova/', views.criar_categoria, name='criar_categoria'),
    path('categorias/editar/<int:id>/', views.editar_categoria, name='editar_categoria'),
    path('categorias/excluir/<int:id>/', views.excluir_categoria, name='excluir_categoria'),

    path('lancamentos/', views.listar_lancamentos, name='listar_lancamentos'),
    path('lancamentos/novo/', views.criar_lancamento, name='criar_lancamento'),
    path('lancamentos/editar/<int:id>/', views.editar_lancamento, name='editar_lancamento'),
    path('lancamentos/excluir/<int:id>/', views.excluir_lancamento, name='excluir_lancamento'),
]
