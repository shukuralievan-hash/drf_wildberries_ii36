from rest_framework import viewsets, generics
from .models import UserProfile, Category, SubCategory, ProductImage, Product, Review
from .serializers import (UserProfileSerializer,CategoryListSerializer,CategoryDetailSerializer,SubCategoryListSerializer,
                          SubCategoryDetailSerializer,ProductImageSerializer, ProductListSerializer, ProductDetailSerializer, ReviewSerializer)
from django_filters.rest_framework import DjangoFilterBackend
from .filters import ProductFilter
from rest_framework.filters import SearchFilter, OrderingFilter
from .pagination import CategoryPagination, SubCategoryPagination, ProductPagination
from rest_framework import permissions

class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer

class CategoryListAPIView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryListSerializer
    pagination_class = CategoryPagination
    permission_classes = [permissions.IsAuthenticated]

class CategoryDetailAPIView(generics.RetrieveAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryDetailSerializer


class SubCategoryListAPIView(generics.ListAPIView):
    queryset = SubCategory.objects.all()
    serializer_class = SubCategoryListSerializer
    pagination_class = SubCategoryPagination

class SubCategoryDetailAPIView(generics.RetrieveAPIView):
    queryset = SubCategory.objects.all()
    serializer_class = SubCategoryDetailSerializer

class ProductImageViewSet(viewsets.ModelViewSet):
    queryset = ProductImage.objects.all()
    serializer_class = ProductImageSerializer

class ProductListAPIView(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductListSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter,OrderingFilter ]
    filterset_class = ProductFilter
    search_fields = ['article', 'product_name']
    ordering_fields = ['price', 'created_date']
    pagination_class = ProductPagination

class ProductDetailAPIView(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductDetailSerializer

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer