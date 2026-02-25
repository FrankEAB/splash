from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import Product, Cart, CartItem, User
from .serializers import ProductSerializer, UserSerializer

# ----------------------------
# Product Views (CBV)
# ----------------------------

class ProductListCreateView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

# ----------------------------
# Add to Cart View (FBV)
# ----------------------------

@api_view(['POST'])
@permission_classes([IsAuthenticated])  # Only logged-in users can access
def add_to_cart(request):
    user = request.user
    product_id = request.data.get('product_id')
    quantity = request.data.get('quantity', 1)

    # Validate product exists
    product = get_object_or_404(Product, id=product_id)

    # Get or create cart for user
    cart, created = Cart.objects.get_or_create(user=user)

    # Get or create cart item
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product
    )

    # Update quantity
    cart_item.quantity += int(quantity)
    cart_item.save()

    return Response({
        "message": "Product added to cart",
        "product": product.name,
        "quantity": cart_item.quantity,
        "total_price": str(cart_item.total_price())
    })

# ----------------------------
# User Registration (FBV)
# ----------------------------

@api_view(['POST'])
def register_user(request):
    """
    Registers a new user. Password is hashed automatically.
    """
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "User registered successfully"}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)