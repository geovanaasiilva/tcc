from django.contrib import admin

from financasApp.models import Usuario, Conta, AdminProgramador, Categoria, Lancamento

# Register your models here.

admin.site.register(Usuario)
admin.site.register(Conta)
admin.site.register(AdminProgramador)
admin.site.register(Categoria)
admin.site.register(Lancamento)