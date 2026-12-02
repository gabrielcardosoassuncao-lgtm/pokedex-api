from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),  # PÁGINA PRINCIPAL
    path("pokemon/<str:nome>/", views.detalhe, name="detalhe"),
    path("sobre/", views.sobre, name="sobre"),
]
