# store/urls.py

from django.urls import path, include
from rest_framework import routers
from .views import (
    UserProfileViewSet,
    CategoryListAPIView, CategoryDetailAPIView,
    SubCategoryListAPIView, SubCategoryDetailAPIView,
    ProductListAPIView, ProductDetailAPIView, ProductImageViewSet,
    ReviewViewSet, RegisterView, LoginView, LogoutView,
    CartViewSet, CartItemViewSet
)

# Настройка роутера для ViewSet
router = routers.DefaultRouter()
router.register(r'users', UserProfileViewSet)
router.register(r'review', ReviewViewSet)

urlpatterns = [
    path('', include(router.urls)),

    # Категории
    path('category/', CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),

    # Подкатегории
    path('subcategory/', SubCategoryListAPIView.as_view(), name='sub_category_list'),
    path('subcategory/<int:pk>/', SubCategoryDetailAPIView.as_view(), name='sub_category_detail'),

    # Продукты
    path('product/', ProductListAPIView.as_view(), name='product_list'),
    path('product/<int:pk>/', ProductDetailAPIView.as_view(), name='product_detail'),

    # Аутентификация
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    # Корзина
    path('cart/', CartViewSet.as_view({'get': 'list', 'post': 'create'}), name='cart_detail'),

    # Элементы корзины
    path('cart_items/', CartItemViewSet.as_view({'get': 'list', 'post': 'create'}), name='cart_items_list'),
    path('cart_items/<int:pk>/', CartItemViewSet.as_view({'put': 'update', 'delete': 'destroy'}), name='cart_items_detail'),
]
