"""
Script to add test customers to the database
Run with: python manage.py shell < add_test_customers.py
"""

from customer.models import Customer
from datetime import datetime, timedelta

# Sample customer data
customers_data = [
    {
        'name': 'John Smith',
        'email': 'john.smith@example.com',
        'phone': '+1-555-0101',
        'address': '123 Main Street, Apt 4B',
        'city': 'New York',
        'country': 'USA'
    },
    {
        'name': 'Sarah Johnson',
        'email': 'sarah.johnson@example.com',
        'phone': '+1-555-0102',
        'address': '456 Oak Avenue',
        'city': 'Los Angeles',
        'country': 'USA'
    },
    {
        'name': 'Michael Brown',
        'email': 'michael.brown@example.com',
        'phone': '+1-555-0103',
        'address': '789 Pine Road',
        'city': 'Chicago',
        'country': 'USA'
    },
    {
        'name': 'Emily Davis',
        'email': 'emily.davis@example.com',
        'phone': '+1-555-0104',
        'address': '321 Elm Street',
        'city': 'Houston',
        'country': 'USA'
    },
    {
        'name': 'David Wilson',
        'email': 'david.wilson@example.com',
        'phone': '+1-555-0105',
        'address': '654 Maple Drive',
        'city': 'Phoenix',
        'country': 'USA'
    },
    {
        'name': 'Lisa Martinez',
        'email': 'lisa.martinez@example.com',
        'phone': '+1-555-0106',
        'address': '987 Cedar Lane',
        'city': 'Philadelphia',
        'country': 'USA'
    },
]

# Add customers to database
for data in customers_data:
    customer, created = Customer.objects.get_or_create(
        email=data['email'],
        defaults={
            'name': data['name'],
            'phone': data['phone'],
            'address': data['address'],
            'city': data['city'],
            'country': data['country']
        }
    )
    if created:
        print(f"✓ Added customer: {customer.name}")
    else:
        print(f"- Customer already exists: {customer.name}")

print(f"\nTotal customers in database: {Customer.objects.count()}")
