from django.urls import path, include

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('fix-images/', views.fix_product_images, name='fix_product_images'),
    path('products/', include('products.urls')),
]
