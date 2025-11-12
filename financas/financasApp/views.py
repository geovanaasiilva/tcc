from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, get_object_or_404, redirect
from .models import Usuario, Conta, AdminProgramador, Categoria, Lancamento


def listar_usuarios(request):
    usuarios = Usuario.objects.all()
    contexto = {'usuarios': usuarios}
    return render(request, 'usuarios/lista.html', contexto)


def detalhe_usuario(request, usuario_id):
    usuario = get_object_or_404(Usuario, pk=usuario_id)
    return render(request, 'usuarios/detalhe.html', {'usuario': usuario})


def adicionar_usuario(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        telefone = request.POST.get('telefone')
        email = request.POST.get('email')

        Usuario.objects.create(nome=nome, telefone=telefone, email=email)
        return redirect('listar_usuarios')

    return render(request, 'usuarios/form.html')


def alterar_usuario(request, usuario_id):
    usuario = get_object_or_404(Usuario, pk=usuario_id)

    if request.method == 'POST':
        usuario.nome = request.POST.get('nome')
        usuario.telefone = request.POST.get('telefone')
        usuario.email = request.POST.get('email')
        usuario.save()
        return redirect('listar_usuarios')

    return render(request, 'usuarios/form.html', {'usuario': usuario})


def excluir_usuario(request, usuario_id):
    usuario = get_object_or_404(Usuario, pk=usuario_id)
    if request.method == 'POST':
        usuario.delete()
        return redirect('listar_usuarios')
    return render(request, 'usuarios/confirmar_exclusao.html', {'usuario': usuario})

def listar_contas(request):
    contas = Conta.objects.all()
    contexto = {'contas': contas}
    return render(request, 'contas/lista.html', contexto)


def detalhe_conta(request, conta_id):
    conta = get_object_or_404(Conta, pk=conta_id)
    return render(request, 'contas/detalhe.html', {'conta': conta})


def adicionar_conta(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        saldo_inicial = request.POST.get('saldo_inicial')

        Conta.objects.create(nome=nome, saldo_inicial=saldo_inicial)
        return redirect('listar_contas')

    return render(request, 'contas/form.html')


def alterar_conta(request, conta_id):
    conta = get_object_or_404(Conta, pk=conta_id)

    if request.method == 'POST':
        conta.nome = request.POST.get('nome')
        conta.saldo_inicial = request.POST.get('saldo_inicial')
        conta.save()
        return redirect('listar_contas')

    return render(request, 'contas/form.html', {'conta': conta})


def excluir_conta(request, conta_id):
    conta = get_object_or_404(Conta, pk=conta_id)
    if request.method == 'POST':
        conta.delete()
        return redirect('listar_contas')
    return render(request, 'contas/confirmar_exclusao.html', {'conta': conta})

def listar_admins(request):
    admins = AdminProgramador.objects.all()
    return render(request, 'admins/lista.html', {'admins': admins})


def adicionar_admin(request):
    if request.method == 'POST':
        usuario = request.POST.get('usuario')
        senha = request.POST.get('senha')
        AdminProgramador.objects.create(usuario=usuario, senha=senha)
        return redirect('listar_admins')
    return render(request, 'admins/form.html')


def alterar_admin(request, admin_id):
    admin = get_object_or_404(AdminProgramador, pk=admin_id)
    if request.method == 'POST':
        admin.usuario = request.POST.get('usuario')
        admin.senha = request.POST.get('senha')
        admin.save()
        return redirect('listar_admins')
    return render(request, 'admins/form.html', {'admin': admin})


def excluir_admin(request, admin_id):
    admin = get_object_or_404(AdminProgramador, pk=admin_id)
    if request.method == 'POST':
        admin.delete()
        return redirect('listar_admins')
    return render(request, 'admins/confirmar_exclusao.html', {'admin': admin})

def listar_categorias(request):
    categorias = Categoria.objects.all()
    contexto = {'categorias': categorias}
    return render(request, 'categorias/lista.html', contexto)


def detalhe_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, pk=categoria_id)
    return render(request, 'categorias/detalhe.html', {'categoria': categoria})


def adicionar_categoria(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        descricao = request.POST.get('descricao')

        Categoria.objects.create(nome=nome, descricao=descricao)
        return redirect('listar_categorias')

    return render(request, 'categorias/form.html')


def alterar_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, pk=categoria_id)

    if request.method == 'POST':
        categoria.nome = request.POST.get('nome')
        categoria.descricao = request.POST.get('descricao')
        categoria.save()
        return redirect('listar_categorias')

    return render(request, 'categorias/form.html', {'categoria': categoria})


def excluir_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, pk=categoria_id)
    if request.method == 'POST':
        categoria.delete()
        return redirect('listar_categorias')
    return render(request, 'categorias/confirmar_exclusao.html', {'categoria': categoria})

def listar_lancamentos(request):
    lancamentos = Lancamento.objects.all()
    contexto = {'lancamentos': lancamentos}
    return render(request, 'lancamentos/lista.html', contexto)


def detalhe_lancamento(request, lancamento_id):
    lancamento = get_object_or_404(Lancamento, pk=lancamento_id)
    return render(request, 'lancamentos/detalhe.html', {'lancamento': lancamento})


def adicionar_lancamento(request):
    contas = Conta.objects.all()
    categorias = Categoria.objects.all()

    if request.method == 'POST':
        tipo = request.POST.get('tipo')
        valor = request.POST.get('valor')
        descricao = request.POST.get('descricao')
        conta_id = request.POST.get('conta')
        categoria_id = request.POST.get('categoria')
        concluido = request.POST.get('concluido') == 'on'

        conta = get_object_or_404(Conta, pk=conta_id)
        categoria = get_object_or_404(Categoria, pk=categoria_id) if categoria_id else None

        Lancamento.objects.create(
            tipo=tipo,
            valor=valor,
            descricao=descricao,
            conta=conta,
            categoria=categoria,
            concluido=concluido
        )

        return redirect('listar_lancamentos')

    contexto = {'contas': contas, 'categorias': categorias}
    return render(request, 'lancamentos/form.html', contexto)


def alterar_lancamento(request, lancamento_id):
    lancamento = get_object_or_404(Lancamento, pk=lancamento_id)
    contas = Conta.objects.all()
    categorias = Categoria.objects.all()

    if request.method == 'POST':
        lancamento.tipo = request.POST.get('tipo')
        lancamento.valor = request.POST.get('valor')
        lancamento.descricao = request.POST.get('descricao')
        lancamento.conta_id = request.POST.get('conta')
        lancamento.categoria_id = request.POST.get('categoria')
        lancamento.concluido = request.POST.get('concluido') == 'on'
        lancamento.save()
        return redirect('listar_lancamentos')

    contexto = {
        'lancamento': lancamento,
        'contas': contas,
        'categorias': categorias
    }
    return render(request, 'lancamentos/form.html', contexto)


def excluir_lancamento(request, lancamento_id):
    lancamento = get_object_or_404(Lancamento, pk=lancamento_id)
    if request.method == 'POST':
        lancamento.delete()
        return redirect('listar_lancamentos')
    return render(request, 'lancamentos/confirmar_exclusao.html', {'lancamento': lancamento})
