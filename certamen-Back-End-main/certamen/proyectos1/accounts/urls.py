from django.urls import path
from . import views

app_name = "accounts"

urlpatterns = [
    path("registro-gestor/", views.registro_gestor, name="registro_gestor"),
    path("registro-lector/", views.registro_lector, name="registro_lector"),
]
