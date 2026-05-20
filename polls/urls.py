from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    home,
    HeaderLogoViewSet,
    HeaderNavbarViewSet,
    AllProductsViewSet,
    PopularItemsViewSet
)

app_name = 'hottur'

router = DefaultRouter()

router.register(r'logo', HeaderLogoViewSet, basename='logo')
router.register(r'navbar', HeaderNavbarViewSet, basename='navbar')
router.register(r'allproducts', AllProductsViewSet, basename='allproducts')
router.register(r'popularproducts', PopularItemsViewSet, basename='popularproducts')

urlpatterns = [
    path('', home),
    path('api/', include(router.urls)),
]