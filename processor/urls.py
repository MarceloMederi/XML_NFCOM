from django.urls import path
from . import views

urlpatterns = [
    path("", views.main, name="main"),
    path("processar/", views.processar, name="processar"),

    path(
        "api/preset/<str:nome>/",
        views.preset_json,
        name="preset_json"
    ),
]