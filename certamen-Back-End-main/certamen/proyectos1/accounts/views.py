from django.shortcuts import render, redirect
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.contrib import messages
from django.http import HttpRequest, HttpResponse

from blog.models import Producto
from .forms import RegistroUsuarioForm


def _asegurar_grupos_y_permisos():
    """
    Crea (si no existen) 2 grupos con permisos distintos sobre el modelo Producto.
    - Gestores de productos: pueden agregar, editar, borrar y ver.
    - Lectores de productos: solo pueden ver.
    """
    content_type = ContentType.objects.get_for_model(Producto)

    # Grupo 1: Gestores
    gestores, _ = Group.objects.get_or_create(name="Gestores de productos")
    perms_gestores = Permission.objects.filter(
        content_type=content_type,
        codename__in=[
            "add_producto",
            "change_producto",
            "delete_producto",
            "view_producto",
        ],
    )
    gestores.permissions.set(perms_gestores)

    # Grupo 2: Lectores
    lectores, _ = Group.objects.get_or_create(name="Lectores de productos")
    perms_lectores = Permission.objects.filter(
        content_type=content_type,
        codename__in=["view_producto"],
    )
    lectores.permissions.set(perms_lectores)

    return gestores, lectores


def registro_gestor(request: HttpRequest) -> HttpResponse:
    """
    Formulario de registro para usuarios 'Gestores de productos'.
    El usuario se marca como staff para poder entrar al panel de Django.
    """
    gestores, _ = _asegurar_grupos_y_permisos()

    if request.method == "POST":
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_staff = True  # puede entrar a /admin/
            user.save()
            user.groups.add(gestores)
            messages.success(
                request,
                "Usuario gestor creado correctamente. Ya puedes iniciar sesión en el panel de Django.",
            )
            return redirect("admin:index")
    else:
        form = RegistroUsuarioForm()

    return render(request, "accounts/registro_gestor.html", {"form": form})


def registro_lector(request: HttpRequest) -> HttpResponse:
    """
    Formulario de registro para usuarios 'Lectores de productos'.
    También se marcan como staff para que puedan entrar al panel.
    """
    _, lectores = _asegurar_grupos_y_permisos()

    if request.method == "POST":
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_staff = True
            user.save()
            user.groups.add(lectores)
            messages.success(
                request,
                "Usuario lector creado correctamente. Ya puedes iniciar sesión en el panel de Django.",
            )
            return redirect("admin:index")
    else:
        form = RegistroUsuarioForm()

    return render(request, "accounts/registro_lector.html", {"form": form})
