#!/usr/bin/env python
"""
Gmail Authentication Diagnostic - Checks if your app password is valid
Usage: python diagnose_gmail.py
"""
import os
import sys
import smtplib
import ssl

print("=" * 70)
print("GMAIL SMTP AUTHENTICATION DIAGNOSTIC")
print("=" * 70)

# Gmail credentials
email_user = 'mohammedarhan0852@gmail.com'
email_password = 'emqoetbblshurixa'
smtp_server = 'smtp.gmail.com'
smtp_port = 587

print(f"\n📧 Testing connection to: {smtp_server}:{smtp_port}")
print(f"   Email: {email_user}")

try:
    # Create SSL context
    context = ssl.create_default_context()
    
    # Connect to Gmail SMTP
    print("\n⏳ Connecting to Gmail SMTP server...")
    server = smtplib.SMTP(smtp_server, smtp_port, timeout=10)
    server.starttls(context=context)
    print("   ✅ TLS connection established")
    
    # Try to login
    print(f"\n⏳ Attempting to login with credentials...")
    server.login(email_user, email_password)
    print("   ✅ LOGIN SUCCESSFUL!")
    print("\n✅ Your Gmail SMTP credentials are VALID and working!")
    
    server.quit()
    
except smtplib.SMTPAuthenticationError as e:
    print(f"\n❌ LOGIN FAILED - Authentication Error")
    print(f"   Error: {str(e)}")
    print("\n⚠️  SOLUTION:")
    print("   1. Go to https://myaccount.google.com/apppasswords")
    print("   2. Select 'Mail' and 'Windows Computer'")
    print("   3. Generate a NEW app-specific password")
    print("   4. Copy and replace EMAIL_HOST_PASSWORD in settings.py")
    print("   5. Make sure 2-Factor Authentication is ENABLED on your account")
    
except smtplib.SMTPException as e:
    print(f"\n❌ SMTP Connection Error: {type(e).__name__}")
    print(f"   Error: {str(e)}")
    
except Exception as e:
    print(f"\n❌ Unexpected error: {type(e).__name__}")
    print(f"   Error: {str(e)}")

print("\n" + "=" * 70)
print("If all tests passed, your Gmail SMTP is working!")
print("If login failed, get an app password and update settings.py")
print("=" * 70)
