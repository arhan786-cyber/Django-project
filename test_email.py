#!/usr/bin/env python
"""
Email configuration test script - Run this to test SMTP settings
Usage: python test_email.py
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project10.settings')
sys.path.insert(0, os.path.dirname(__file__))
django.setup()

from django.core.mail import send_mail, EmailMessage
from django.conf import settings
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from datetime import datetime

print("=" * 60)
print("EMAIL CONFIGURATION TEST")
print("=" * 60)

print(f"\n📧 Email Settings:")
print(f"  Backend: {settings.EMAIL_BACKEND}")
print(f"  Host: {settings.EMAIL_HOST}")
print(f"  Port: {settings.EMAIL_PORT}")
print(f"  TLS: {settings.EMAIL_USE_TLS}")
print(f"  User: {settings.EMAIL_HOST_USER}")
print(f"  From: {settings.DEFAULT_FROM_EMAIL}")

print("\n" + "=" * 60)
print("Sending Test Emails...")
print("=" * 60)

# Test data
test_data = {
    'name': 'Test User',
    'email': 'mohammedarhan0852@gmail.com',
    'subject': 'Test Email from Django',
    'message': 'This is a test email to verify SMTP configuration is working correctly.',
    'submitted_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
}

try:
    # Test 1: Send simple text email
    print("\n1️⃣  Testing simple text email...")
    send_mail(
        subject='Test Email from Django',
        message='This is a test email. If you receive this, SMTP is working!',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=['mohammedarhan0852@gmail.com'],
        fail_silently=False,
    )
    print("   ✅ Simple email sent successfully!")
except Exception as e:
    print(f"   ❌ Error: {str(e)}")

try:
    # Test 2: Send HTML email with thank you template
    print("\n2️⃣  Testing HTML thank you email...")
    thank_html = render_to_string('email_thank_you.html', test_data)
    thank_text = strip_tags(thank_html)
    
    thank_email = EmailMessage(
        subject='Thank You for Testing',
        body=thank_text,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=['mohammedarhan0852@gmail.com']
    )
    thank_email.content_subtype = 'html'
    thank_email.body = thank_html
    thank_email.send(fail_silently=False)
    print("   ✅ HTML thank you email sent successfully!")
except Exception as e:
    print(f"   ❌ Error: {str(e)}")

try:
    # Test 3: Send admin notification
    print("\n3️⃣  Testing HTML admin notification email...")
    admin_html = render_to_string('email_admin_notification.html', test_data)
    admin_text = strip_tags(admin_html)
    
    admin_email = EmailMessage(
        subject='Test Admin Notification',
        body=admin_text,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=['mohammedarhan0852@gmail.com']
    )
    admin_email.content_subtype = 'html'
    admin_email.body = admin_html
    admin_email.send(fail_silently=False)
    print("   ✅ Admin notification email sent successfully!")
except Exception as e:
    print(f"   ❌ Error: {str(e)}")

print("\n" + "=" * 60)
print("✅ All tests completed! Check your email inbox.")
print("=" * 60)
