from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # ------------------ Apps principales ------------------
    path('', include(('core.urls', 'core'), namespace='core')),
    path('productos/', include('productos.urls')),
    path('noticias/', include('noticias.urls')),
    path('blog/', include('blog.urls')),

    # ------------------ Nuevas apps solicitadas ------------------
    path('accounts/', include('accounts.urls')),      # Registro de usuarios y grupos
    path('api/', include('api.urls')),                # API GET/POST
    path('front-api/', include('api_front.urls')),  # App que consume la API
]

# ------------------ Error 404 personalizado ------------------
handler404 = 'core.views.custom_404'

# ------------------ Archivos en modo DEBUG ------------------
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
