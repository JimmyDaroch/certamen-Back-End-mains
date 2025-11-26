from django.urls import path
from . import views

app_name = "api_front"

urlpatterns = [
    path("productos/", views.lista_productos_desde_api, name="lista_productos_api"),
]
