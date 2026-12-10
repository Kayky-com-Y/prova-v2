from django.shortcuts import render, redirect
from .models import Evento, Local, Categoria, Atividade, Inscricao, Relatorio, Event, Ingresso
from django.shortcuts import get_object_or_404
from django.db import transaction

from django.utils import timezone
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy, reverse

from django.contrib.auth.mixins import LoginRequiredMixin

from .forms import EventModelForm, IngressoFormSet


from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin


class AuthorRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.get_object().author == self.request.user

class IngressoFormSetMixin:
    def get_formset(self):
        if self.request.method == "POST":
            return IngressoFormSet(self.request.POST, instance=self.object)
        return IngressoFormSet(instance=self.object)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if "formset" not in context:
            context["formset"] = self.get_formset()
        return context

    def form_valid(self, form):
        formset = self.get_formset()

        if not formset.is_valid():
            return self.render_to_response(
                self.get_context_data(form=form, formset=formset)
            )

        with transaction.atomic():
            self.object = form.save()
            formset.instance = self.object
            formset.save()

        return redirect(self.get_success_url())

class EventDetailView(DetailView):
    model = Event
    template_name = "event_detalhe.html"
    context_object_name = "event"


class EventCreateView(LoginRequiredMixin, IngressoFormSetMixin, CreateView):
    model = Event
    form_class = EventModelForm
    template_name = "event_form.html"

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("event_detalhe", kwargs={"pk": self.object.pk})


class EventUpdateView(LoginRequiredMixin, AuthorRequiredMixin, IngressoFormSetMixin, UpdateView):
    model = Event
    form_class = EventModelForm
    template_name = "event_form.html"
    success_url = reverse_lazy("event_list")


class EventDeleteView(LoginRequiredMixin, AuthorRequiredMixin, DeleteView):
    model = Event
    template_name = "event_confirm_delete.html"
    success_url = reverse_lazy("event_list")

class EventListView(ListView):
    model = Event
    template_name = "event_index.html"
    context_object_name = "events"

    def get_queryset(self):
        hoje = timezone.localdate()
        return Event.objects.filter(date__gte=hoje).order_by("date")

# Create your views here.

def index(request):
    eventos = Evento.objects.all()
    categoria_id = request.GET.get('categoria')

    if categoria_id:
        eventos = eventos.filter(categoria__id=categoria_id)

    context = {
        'eventos': eventos,
        'categorias': Categoria.objects.all(),
        'categoria_selecionada': int(categoria_id) if categoria_id else None
    }
    return render(request, 'index.html', context)

def eventos_detalhes(request, evento_id):
    evento = get_object_or_404(Evento, pk=evento_id)
    atividades = Atividade.objects.filter(evento=evento)
    if evento.relatorio:
        relatorio = evento.relatorio
    else:
        relatorio = None

    context = {
        'evento': evento,
        'atividades': atividades,
        'vagas_restantes': evento.vagas_restantes(),
        'relatorio': relatorio
    }
    return render(request, 'evento_detalhes.html', context)

def local(request, local_id):
    local = get_object_or_404(Local, pk=local_id)
    eventos = Evento.objects.filter(local=local)

    context = {
        'local': local,
        'eventos': eventos,
        'capacidade': local.capacidade,
    }
    return render(request, 'local.html', context)