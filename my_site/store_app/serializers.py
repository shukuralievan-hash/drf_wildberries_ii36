from rest_framework import serializers
from .models import UserProfile, Category, SubCategory, ProductImage, Product, Review

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class UserProfileNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username']

class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'category_name', 'category_image']

class CategoryNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['category_name',]


class SubCategoryNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = ['subcategory_name',]

class CategoryDetailSerializer(serializers.ModelSerializer):
    sub_category = SubCategoryNameSerializer(read_only=True, many=True)
    class Meta:
        model = Category
        fields = ['category_name', 'sub_category']

class SubCategoryListSerializer(serializers.ModelSerializer):
    category = CategoryNameSerializer()
    class Meta:
        model = SubCategory
        fields = ['id', 'subcategory_name', 'category']

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['product_image']

class ProductListSerializer(serializers.ModelSerializer):
    photo_product = ProductImageSerializer(many=True, read_only=True)
    average_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()
    class Meta:
        model = Product
        fields = ['id', 'product_name', 'price', 'subcategory', 'photo_product', 'average_rating', 'count_people']

    def get_average_rating(self, obj):
        return obj.get_average_rating()

    def get_count_people(self, obj):
        return obj.get_count_people()

class SubCategoryDetailSerializer(serializers.ModelSerializer) :
    category = CategoryNameSerializer()
    product_sub = ProductListSerializer(read_only=True, many=True)
    class Meta:
        model = SubCategory
        fields = ['subcategory_name', 'category', 'product_sub']

class ReviewProductSerializer(serializers.ModelSerializer):
    created_date = serializers.DateField(format('%d-%m-%Y'))
    user = UserProfileNameSerializer()
    class Meta:
        model = Review
        fields = [ 'user', 'comment', 'rating', 'created_date']


class ProductDetailSerializer(serializers.ModelSerializer):
    subcategory = SubCategoryNameSerializer()
    photo_product = ProductImageSerializer(many=True, read_only=True)
    created_date = serializers.DateField(format('%d-%m-%Y'))
    review_product = ReviewProductSerializer(many=True, read_only=True)
    average_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()
    class Meta:
        model = Product
        fields = ['product_name', 'price', 'description', 'subcategory', 'average_rating', 'count_people',
                  'product_type', 'article', 'photo_product', 'video', 'created_date', 'review_product']

    def get_average_rating(self, obj):
        return obj.get_average_rating()

    def get_count_people(self, obj):
        return obj.get_count_people()

class ReviewSerializer(serializers.ModelSerializer):
    created_date = serializers.DateField(format('%d-%m-%Y'))
    user = UserProfileNameSerializer()
    product = ProductListSerializer()
    class Meta:
        model = Review
        fields = ['id', 'user', 'product', 'comment', 'rating', 'created_date']












