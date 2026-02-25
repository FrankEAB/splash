from django.urls import path
from .views import ProductListCreateView, ProductDetailView, add_to_cart, register_user
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    # Product CRUD
    path('products/', ProductListCreateView.as_view(), name='product-list-create'),
    path('products/<int:pk>/', ProductDetailView.as_view(), name='product-detail'),

    # Cart
    path('cart/add/', add_to_cart, name='add-to-cart'),

    # Authentication
    path('register/', register_user, name='register'),                 # User registration
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),   # JWT login
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),  # JWT refresh
]