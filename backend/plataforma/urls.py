from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # 🔑 ALLAUTH PRIMEIRO (antes de qualquer app)
    path("accounts/", include("allauth.urls")),

    # Admin
    path("admin/", admin.site.urls),

    # App principal
    path("", include("core.urls")),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
