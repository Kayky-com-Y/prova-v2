from django.urls import path
from .views import (index, eventos_detalhes, local, EventListView, EventCreateView, EventDetailView, EventUpdateView, EventDeleteView,)

urlpatterns = [
    path("", index, name="index"),
    path("eventos/<int:evento_id>/", eventos_detalhes, name="evento_detalhes"),
    path("locais/<int:local_id>/", local, name="local"),

    path("eventos/", EventListView.as_view(), name="event_list"),
    path("new/", EventCreateView.as_view(), name="create"),
    path("<int:pk>/", EventDetailView.as_view(), name="event_detalhe"),
    path("<int:pk>/edit/", EventUpdateView.as_view(), name="event_update"),
    path("<int:pk>/delete/", EventDeleteView.as_view(), name="event_delete"),
]