from django.shortcuts import render, get_object_or_404, redirect
from .models import Conta, Categoria, Lancamento
from .forms import ContaForm, CategoriaForm, LancamentoForm

# -------------------- CONTAS --------------------
def listar_contas(request):
    contas_salvas = Conta.objects.all()
    return render(request, 'core/conta_list.html', {'minhas_contas': contas_salvas})

def criar_conta(request):
    if request.method == 'POST':
        form = ContaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_contas')
    else:
        form = ContaForm()
    return render(request, 'core/conta_form.html', {'form': form})

def editar_conta(request, id):
    conta = get_object_or_404(Conta, id=id)
    if request.method == 'POST':
        form = ContaForm(request.POST, instance=conta)
        if form.is_valid():
            form.save()
            return redirect('listar_contas')
    else:
        form = ContaForm(instance=conta)
    return render(request, 'core/conta_form.html', {'form': form})

def excluir_conta(request, id):
    conta = get_object_or_404(Conta, id=id)
    conta.delete()
    return redirect('listar_contas')


# -------------------- CATEGORIAS --------------------
def listar_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'core/categoria_list.html', {'minhas_categorias': categorias})

def criar_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_categorias')
    else:
        form = CategoriaForm()
    return render(request, 'core/categoria_form.html', {'form': form})

def editar_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            return redirect('listar_categorias')
    else:
        form = CategoriaForm(instance=categoria)
    return render(request, 'core/categoria_form.html', {'form': form})

def excluir_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    categoria.delete()
    return redirect('listar_categorias')


# -------------------- LANCAMENTOS --------------------
def listar_lancamentos(request):
    lancamentos = Lancamento.objects.all()
    return render(request, 'core/lancamento_list.html', {'meus_lancamentos': lancamentos})

def criar_lancamento(request):
    if request.method == 'POST':
        form = LancamentoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_lancamentos')
    else:
        form = LancamentoForm()
    return render(request, 'core/lancamento_form.html', {'form': form})

def editar_lancamento(request, id):
    lancamento = get_object_or_404(Lancamento, id=id)
    if request.method == 'POST':
        form = LancamentoForm(request.POST, instance=lancamento)
        if form.is_valid():
            form.save()


