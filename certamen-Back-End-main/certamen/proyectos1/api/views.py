# api/views.py
import json
from decimal import Decimal, InvalidOperation

from django.http import JsonResponse, HttpRequest, HttpResponse
from django.views import View
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

from blog.models import Producto


@method_decorator(csrf_exempt, name="dispatch")
class ProductoApiView(View):
    """
    API sencilla sin autenticación:
    - GET: devuelve lista de productos en formato JSON.
    - POST: crea un nuevo producto recibiendo JSON.
      Campos esperados: nombre, descripcion, precio.
    """

    def get(self, request: HttpRequest) -> HttpResponse:
        productos = Producto.objects.all().values(
            "id", "nombre", "descripcion", "precio", "created", "updated"
        )
        return JsonResponse(list(productos), safe=False, status=200)

    def post(self, request: HttpRequest) -> HttpResponse:
        try:
            data = json.loads(request.body.decode("utf-8"))
        except json.JSONDecodeError:
            return JsonResponse({"error": "JSON inválido"}, status=400)

        nombre = data.get("nombre")
        descripcion = data.get("descripcion")
        precio = data.get("precio")

        if not (nombre and descripcion and precio is not None):
            return JsonResponse(
                {"error": "Faltan campos: nombre, descripcion o precio"}, status=400
            )

        try:
            precio_decimal = Decimal(str(precio))
        except (InvalidOperation, TypeError):
            return JsonResponse({"error": "El precio no es válido"}, status=400)

        producto = Producto.objects.create(
            nombre=nombre,
            descripcion=descripcion,
            precio=precio_decimal,
        )

        respuesta = {
            "id": producto.id,
            "nombre": producto.nombre,
            "descripcion": producto.descripcion,
            "precio": str(producto.precio),
            "created": producto.created.isoformat(),
            "updated": producto.updated.isoformat(),
        }
        return JsonResponse(respuesta, status=201)
