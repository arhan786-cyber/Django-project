#!/usr/bin/env python
"""
Email Backend Switcher for project10
This script helps switch between console and SMTP backends for testing
"""
import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project10.settings')
django.setup()

from django.core.mail import send_mail, EmailMessage
from django.conf import settings
from django.template.loader import render_to_string
from django.utils.html import strip_tags

def test_console_backend():
    """Test email sending with console backend (emails appear in terminal)"""
    print("\n" + "="*60)
    print("TESTING CONSOLE BACKEND (Emails will print to terminal)")
    print("="*60)
    
    context = {
        'name': 'Test User',
        'email': 'test@example.com',
        'subject': 'Test Subject',
        'message': 'This is a test message',
        'submitted_at': '2024-01-01 12:00:00'
    }
    
    # Test admin email
    try:
        print("\n📧 Sending test ADMIN email...")
        admin_html = render_to_string('email_admin_notification.html', context)
        admin_email = EmailMessage(
            subject='[TEST] New Contact Form: Test Subject',
            body=admin_html,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[settings.EMAIL_HOST_USER]
        )
        admin_email.content_subtype = 'html'
        admin_email.send()
        print("✅ Admin email prepared (should appear above)")
    except Exception as e:
        print(f"❌ Admin email failed: {type(e).__name__}: {str(e)}")
    
    # Test customer email
    try:
        print("\n📧 Sending test CUSTOMER email...")
        customer_html = render_to_string('email_thank_you.html', context)
        customer_email = EmailMessage(
            subject='[TEST] Thank You for Contacting Barber X',
            body=customer_html,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=['test@example.com']
        )
        customer_email.content_subtype = 'html'
        customer_email.send()
        print("✅ Customer email prepared (should appear above)")
    except Exception as e:
        print(f"❌ Customer email failed: {type(e).__name__}: {str(e)}")
    
    print("\n" + "="*60)
    print("CONSOLE BACKEND TEST COMPLETE")
    print("If you see email content above, templates are working!")
    print("="*60 + "\n")

def test_smtp_backend():
    """Test email sending with Gmail SMTP backend"""
    print("\n" + "="*60)
    print("TESTING GMAIL SMTP BACKEND")
    print("="*60)
    print(f"Email Host: {settings.EMAIL_HOST}")
    print(f"Email Port: {settings.EMAIL_PORT}")
    print(f"Email TLS: {getattr(settings, 'EMAIL_USE_TLS', False)}")
    print(f"Email SSL: {getattr(settings, 'EMAIL_USE_SSL', False)}")
    print(f"From Email: {settings.EMAIL_HOST_USER}")
    print("="*60)
    
    # Test simple connection
    try:
        print("\n🔗 Testing SMTP connection...")
        from django.core.mail.backends.smtp import EmailBackend
        backend = EmailBackend(
            host=settings.EMAIL_HOST,
            port=settings.EMAIL_PORT,
            username=settings.EMAIL_HOST_USER,
            password=settings.EMAIL_HOST_PASSWORD,
            use_tls=getattr(settings, 'EMAIL_USE_TLS', False),
            use_ssl=getattr(settings, 'EMAIL_USE_SSL', False),
            fail_silently=False
        )
        backend.open()
        print("✅ SMTP connection successful!")
        backend.close()
    except Exception as e:
        print(f"❌ SMTP connection failed: {type(e).__name__}")
        print(f"   Error: {str(e)}")
        return
    
    # Test email send
    try:
        print("\n📧 Sending test email via SMTP...")
        send_mail(
            '[TEST] Gmail SMTP is working!',
            'If you see this, Gmail SMTP backend is configured correctly.',
            settings.DEFAULT_FROM_EMAIL,
            [settings.EMAIL_HOST_USER],
            fail_silently=False
        )
        print("✅ Test email sent successfully!")
    except Exception as e:
        print(f"❌ Email send failed: {type(e).__name__}")
        print(f"   Error: {str(e)}")
    
    print("\n" + "="*60 + "\n")

if __name__ == '__main__':
    current_backend = settings.EMAIL_BACKEND
    print(f"\n🔧 Current Email Backend: {current_backend}")
    
    if 'console' in current_backend.lower():
        print("ℹ️  Running CONSOLE backend test (emails will print to terminal)")
        test_console_backend()
    elif 'smtp' in current_backend.lower():
        print("ℹ️  Running SMTP backend test (trying to send real emails)")
        test_smtp_backend()
    else:
        print("⚠️  Unknown email backend!")
