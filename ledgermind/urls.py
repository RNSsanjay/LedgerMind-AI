from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("ai/", include("ai_services.urls")),
    path("accounting/", include("accounting.urls")),
    path("banking/", include("banking.urls")),
    path("gst/", include("gst.urls")),
    path("inventory/", include("inventory.urls")),
    path("scrap/", include("scrap.urls")),
    path("documents/", include("documents.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
