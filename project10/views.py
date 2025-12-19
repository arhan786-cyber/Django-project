from django.shortcuts import render, redirect
from ourservice.models import Service
from aboutus.models import AboutUs
from contactApp.models import Contact
from customer.models import Customer
from django.contrib import messages
from django.core.mail import EmailMultiAlternatives
from django.conf import settings
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from datetime import datetime
import requests
import json


def HomePage(request):
    serviceData = Service.objects.all()
    aboutData = AboutUs.objects.all()

    data = {
        'serviceData': serviceData,
        'aboutData': aboutData,
    }
    return render(request, 'index.html', data)

def customers_list(request):
    """Fetch and display customers from the database"""
    try:
        # Fetch customers from database
        customers = Customer.objects.all().values(
            'id', 'name', 'email', 'phone', 'address', 'city', 'country', 'created_at', 'updated_at'
        )
        customers = list(customers)
        error_message = None
        customer_count = len(customers)
    except Exception as e:
        customers = []
        error_message = f"Error fetching customers: {str(e)}"
        customer_count = 0
    
    context = {
        'customers': customers,
        'error_message': error_message,
        'customer_count': customer_count,
    }
    
    return render(request, 'customers.html', context)


def photos_gallery(request):
    """Fetch and display photos from JSONPlaceholder API"""
    photos = []
    error_message = None
    
    try:
        # Fetch photos from JSONPlaceholder API
        api_url = 'https://jsonplaceholder.typicode.com/photos'
        response = requests.get(api_url, timeout=10, verify=True, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        
        if response.status_code == 200:
            photos = response.json()
            # Limit to first 20 photos for performance
            photos = photos[:20]
            
            # Use Picsum Photos for better image loading instead of placeholder.com
            for i, photo in enumerate(photos):
                # Use picsum.photos which provides actual images
                photo['thumbnailUrl'] = f'https://picsum.photos/150/150?random={photo["id"]}'
                photo['url'] = f'https://picsum.photos/600/600?random={photo["id"]}'
        else:
            error_message = f"API returned status code: {response.status_code}"
    except requests.exceptions.ConnectionError:
        error_message = "Could not connect to the API. Please check your internet connection."
    except requests.exceptions.Timeout:
        error_message = "API request timed out. Please try again."
    except json.JSONDecodeError:
        error_message = "Invalid JSON response from API."
    except Exception as e:
        error_message = f"Error fetching photos: {str(e)}"
    
    context = {
        'photos': photos,
        'error_message': error_message,
        'photo_count': len(photos) if photos else 0,
    }
    
    return render(request, 'photos.html', context)


def about(request):
    aboutData = AboutUs.objects.all()
    return render(request, 'about.html', {'aboutData': aboutData})


def service(request):
    serviceData = Service.objects.all()
    return render(request, 'service.html', {'serviceData': serviceData})


def price(request):
    return render(request, 'price.html')


def team(request):
    return render(request, 'team.html')


def portfolio(request):
    return render(request, 'portfolio.html')


def blog(request):
    return render(request, 'blog.html')


def single(request):
    return render(request, 'single.html')


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message_text = request.POST.get('message')
        try:
            # Save contact
            contact_obj = Contact.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message_text
            )

            # Prepare email to user (thank you)
            user_context = {
                'name': name,
                'subject': subject,
                'message': message_text,
            }
            user_html = render_to_string('email_thank_you.html', user_context)
            user_plain = strip_tags(user_html)

            user_email = EmailMultiAlternatives(
                subject='Thank you for contacting Barber X',
                body=user_plain,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[email],
            )
            user_email.attach_alternative(user_html, 'text/html')
            user_email.send(fail_silently=False)

            # Prepare email to admin (notification)
            admin_context = {
                'name': name,
                'email': email,
                'subject': subject,
                'message': message_text,
                'submitted_at': contact_obj.created_at,
            }
            admin_html = render_to_string('email_admin_notification.html', admin_context)
            admin_plain = strip_tags(admin_html)

            admin_to = [getattr(settings, 'ADMIN_EMAIL', settings.DEFAULT_FROM_EMAIL)]
            admin_email = EmailMultiAlternatives(
                subject=f'New contact form submission: {subject}',
                body=admin_plain,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=admin_to,
            )
            admin_email.attach_alternative(admin_html, 'text/html')
            admin_email.send(fail_silently=False)

            messages.success(request, 'Your message has been sent successfully.')
            return redirect('contact')
        except Exception as e:
            messages.error(request, f'There was an error sending your message: {e}')
    return render(request, 'contact.html')