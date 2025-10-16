from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PetViewSet, OwnerViewSet

# Crear el router para las APIs
router = DefaultRouter()
router.register(r'pets', PetViewSet, basename='pet')
router.register(r'owners', OwnerViewSet, basename='owner')

urlpatterns = [
    path('', include(router.urls)),
]
