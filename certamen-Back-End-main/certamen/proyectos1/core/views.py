from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.conf import settings
from django.core.mail import send_mail


def home(request: HttpRequest) -> HttpResponse:
    return render(request, "core/home.html")


def q_somos(request: HttpRequest) -> HttpResponse:
    # Ojo con el nombre del template (en tu proyecto es Qsomos.html)
    return render(request, "core/Qsomos.html")


def faq(request: HttpRequest) -> HttpResponse:
    return render(request, "core/faq.html")


def galeria(request: HttpRequest) -> HttpResponse:
    return render(request, "core/galeria.html")


def contact(request: HttpRequest) -> HttpResponse:
    """
    Formulario de contacto:
    - Muestra el formulario.
    - Envia el correo a Mailtrap al hacer POST.
    """
    if request.method == "POST":
        nombre = request.POST.get("nombre", "").strip()
        email = request.POST.get("email", "").strip()
        asunto = request.POST.get("asunto", "").strip()
        mensaje = request.POST.get("mensaje", "").strip()

        if not (nombre and email and asunto and mensaje):
            messages.error(request, "Todos los campos son obligatorios.")
        else:
            cuerpo = (
                f"Nombre: {nombre}\n"
                f"Email: {email}\n"
                f"Asunto: {asunto}\n\n"
                f"Mensaje:\n{mensaje}"
            )
            try:
                send_mail(
                    subject=f"[Contacto Web] {asunto}",
                    message=cuerpo,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[settings.DEFAULT_FROM_EMAIL],
                    fail_silently=False,
                )
                messages.success(
                    request,
                    "Tu mensaje fue enviado correctamente. Revisa la bandeja de Mailtrap.",
                )
                return redirect("core:contact")
            except Exception:
                messages.error(
                    request,
                    "Ocurrió un problema al enviar el correo. "
                    "Verifica la configuración de Mailtrap.",
                )

    return render(request, "core/contact.html")


def preview_404(request: HttpRequest) -> HttpResponse:
    return render(request, "core/404.html", status=404)


def custom_404(request: HttpRequest, exception) -> HttpResponse:
    return render(request, "core/404.html", status=404)
