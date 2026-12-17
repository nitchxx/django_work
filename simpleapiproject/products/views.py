from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def product_list(request):
    products = [
        {"name": "Laptop", "price": 55000, "category": "Electronics"},
        {"name": "Running Shoes", "price": 2500, "category": "Footwear"},
        {"name": "Coffee Mug", "price": 350, "category": "Kitchen"},
    ]
    return Response(products)