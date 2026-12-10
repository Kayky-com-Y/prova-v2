from django.contrib import admin
from .models import Local, Categoria, Evento, Atividade, Inscricao, Relatorio, Event
# Register your models here.

from .forms import EventModelForm

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    form = EventModelForm

class AtividadeInline(admin.TabularInline):
    model = Atividade
    extra = 1

class RelatorioInline(admin.TabularInline):
    model = Relatorio
    max_num = 1
    extra = 0

@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'inicio', 'Local')
    list_filter = ('Local', 'categoria')
    search_fields = ('titulo',)
    inlines = [AtividadeInline, RelatorioInline]

admin.site.register(Local)
admin.site.register(Categoria)
admin.site.register(Atividade)
admin.site.register(Inscricao)
admin.site.register(Relatorio)
