from os import name

from rest_framework import routers
from django.urls import path, include
from .views import (UserProfileViewSet, CategoryListAPIView,CategoryDetailAPIView, SubCategoryListAPIView,SubCategoryDetailAPIView,
                    ProductImageViewSet, ProductListAPIView, ProductDetailAPIView, ReviewViewSet)

router = routers.DefaultRouter()

router.register('users', UserProfileViewSet)
router.register('product_image', ProductImageViewSet)
router.register('review', ReviewViewSet)





urlpatterns = [
    path('', include(router.urls)),
    path('products/', ProductListAPIView.as_view(), name='product_list'),
    path('products/<int:pk>/', ProductDetailAPIView.as_view(), name='product_detail'),
    path('category/', CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('sub_category/', SubCategoryListAPIView.as_view(), name='sub_category_list'),
    path('sub_category/<int:pk>/', SubCategoryDetailAPIView.as_view(), name='sub_category_detail'),
]