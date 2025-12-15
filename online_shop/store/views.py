from .serializer import (UserProfileSerializer, CategoryListSerializer,
                         CategoryDetailSerializer, SubCategoryListSerializer, SubCategoryDetailSerializer,
                         ProductListSerializer, ProductDetailSerializer,
                         ProductImageSerializer, ReviewsSerializer, CartSerializer
                         , CartItemSerializer)
from .models import (UserProfile, Category, SubCategory,Product,ProductImage,
                     Reviews, Cart, CartItem)
from rest_framework import viewsets, generics, permissions
from django_filters.rest_framework import DjangoFilterBackend
from  .filters import ProductFilter
from rest_framework.filters import SearchFilter, OrderingFilter
from .pagination import CategoryPagination, ProductPagination


class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    pagination_class = CategoryPagination

    def get_queryset(self):
        return UserProfile.objects.filter(id=self.request.user.id)

class CategoryListAPIView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryListSerializer

class CategoryDetailAPIView(generics.RetrieveAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryDetailSerializer

class SubCategoryListAPIView(generics.ListAPIView):
    queryset = SubCategory.objects.all()
    serializer_class = SubCategoryListSerializer

class SubCategoryDetailAPIView(generics.RetrieveAPIView):
    queryset = SubCategory.objects.all()
    serializer_class = SubCategoryDetailSerializer

class ProductListAPIView(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductListSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = ProductFilter
    search_fields = ['product_name']
    ordering_fields = ['price', 'created_date']
    pagination_class = ProductPagination
    permission_classes = [permissions.IsAuthenticated]


class ProductDetailAPIView(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductDetailSerializer

class ProductImageViewSet(viewsets.ModelViewSet):
    queryset = ProductImage.objects.all()
    serializer_class = ProductImageSerializer

class ReviewsViewSet(viewsets.ModelViewSet):
    queryset = Reviews.objects.all()
    serializer_class = ReviewsSerializer
    permissions_classes = [permissions.IsAuthenticated]
    