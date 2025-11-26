from django.shortcuts import render
from django.http import HttpRequest, HttpResponse


def lista_productos_desde_api(request: HttpRequest) -> HttpResponse:
    """
    Vista que solo renderiza la plantilla.
    El consumo de la API se hace con fetch() en JavaScript.
    """
    return render(request, "api_front/lista_productos.html")
