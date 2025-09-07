from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import GanhoViewSet

router = DefaultRouter()
router.register(r'ganhos', GanhoViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
