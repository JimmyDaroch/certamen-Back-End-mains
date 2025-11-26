# api/urls.py
from django.urls import path
from .views import ProductoApiView

urlpatterns = [
    path("productos/", ProductoApiView.as_view(), name="api_productos"),
]
