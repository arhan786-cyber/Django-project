from django.shortcuts import render
from rest_framework import viewsets
from .models import Customer
from .serializers import CustomerSerializer

# Create your views here.

class CustomerViewSet(viewsets.ModelViewSet):
    """
    API ViewSet for Customer model
    
    Methods:
    - GET /api/customers/ - List all customers
    - POST /api/customers/ - Create new customer
    - GET /api/customers/{id}/ - Get customer details
    - PUT /api/customers/{id}/ - Update customer
    - DELETE /api/customers/{id}/ - Delete customer
    """
    queryset = Customer.objects.all().order_by('-created_at')
    serializer_class = CustomerSerializer
    search_fields = ['name', 'email', 'city']
    ordering_fields = ['created_at', 'name', 'city']
    ordering = ['-created_at']

