from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings
from rest_framework.routers import DefaultRouter

from cids.api_views import CidViewSet
from medications.api_views import MedicationViewSet

router = DefaultRouter()
router.register(r'cids', CidViewSet)
router.register(r'medications', MedicationViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)