from .models import (UserProfile, Category, SubCategory, Product,
                     ProductImage, Reviews, Cart, CartItem)
from rest_framework import serializers

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class UserProfileSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name']

class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'category_image', 'category_name', 'sub_category')

class CategoryDetailSerializer(serializers.ModelSerializer):
    sub_category = CategoryListSerializer(many=True, read_only=True)

    class Meta:
        model = Category
        fields = ('category_name', 'sub_category')

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['image']

class ProductListSerializer(serializers.ModelSerializer):
    product_images = ProductImageSerializer(many=True, read_only=True)
    created_date = serializers.DateTimeField(format='%d-%m-%Y', read_only=True)

    class Meta:
        model = Product
        fields = ['id', 'product_name', 'price', 'product_type', 'product_images', 'created_date']


class SubCategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = ['id', 'subcategory_name', 'category_image']

class SubCategoryNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = ['subcategory_name']


class SubCategoryDetailSerializer(serializers.ModelSerializer):
    products = ProductListSerializer(many=True, read_only=True)
    class Meta:
        model = SubCategory
        fields = ['subcategory_name', 'products']


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['image']

class ReviewsSerializer(serializers.ModelSerializer):
    created_date = serializers.DateTimeField(format='%d-%m-%Y')
    user = UserProfileSimpleSerializer()

    class Meta:
        model = Reviews
        fields = ['user', 'stars', 'comment', 'created_date']


class ProductDetailSerializer(serializers.ModelSerializer):
    product_images = ProductImageSerializer(many=True, read_only=True)
    created_date = serializers.DateTimeField(format='%d-%m-%Y')
    sub_category = SubCategoryListSerializer()
    reviews = ReviewsSerializer(many=True, read_only=True)


    class Meta:
        model = Product
        fields = ['product_name', 'price', 'sub_category', 'product_images',
                  'video', 'article_number', 'description', 'product_type', 'created_date', 'reviews']



class CartSerializer(serializers.ModelSerializer):
   class Meta:
        model = Cart
        fields = '__all__'

class CartItemSerializer(serializers.ModelSerializer):
    product = ProductListSerializer(read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all(), write_only=True, source='product')

    total_price = serializers.SerializerMethodField()
    class Meta:
        model = CartItem

    class Meta:
        model = CartItem
        fields = ['id', 'product', 'product_id', 'quantity', 'total_price']

    def get_total_price(self, obj):
        return obj.get_total_price()

class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)

    class Meta:
        model = Cart
        fields = ['id', 'user', 'items', 'total_price']

    def get_total_price(self, obj):
        return obj.get_total_price()
