from django import forms

from django.forms import inlineformset_factory
from .models import Event, Ingresso


class EventModelForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ["title", "date", "capacity", "is_online", "link", "banner"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }

    def clean_title(self):
        title = self.cleaned_data["title"]
        return title.strip()

    def clean(self):
        cleaned_data = super().clean()
        is_online = cleaned_data.get("is_online")
        link = cleaned_data.get("link")

        if is_online and not link:
            self.add_error("link", "O link é obrigatório para eventos online.")

        return cleaned_data

IngressoFormSet = inlineformset_factory(Event, Ingresso, fields=("nome", "preco"), extra=1, min_num=1,
 validate_min=True, can_delete=True,
)