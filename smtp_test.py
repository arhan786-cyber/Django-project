"""
Run this to test SMTP delivery using your current environment variables and Django settings.
Do NOT commit credentials. Set env vars first (PowerShell examples below).

PowerShell (temporary for session):
$env:EMAIL_HOST_USER = 'youremail@gmail.com'
$env:EMAIL_HOST_PASSWORD = 'your-16-char-app-password'
$env:ADMIN_EMAIL = 'admin@yourdomain.com'

Or persist with setx (restart shell after):
setx EMAIL_HOST_USER 'youremail@gmail.com'
setx EMAIL_HOST_PASSWORD 'your-16-char-app-password'
setx ADMIN_EMAIL 'admin@yourdomain.com'

Then run:
python smtp_test.py

The script prints success or exception details returned by the SMTP server.
"""
import os
import django
from django.conf import settings

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project10.settings')
django.setup()
from django.core.mail import EmailMultiAlternatives

TEST_RECIPIENT = os.environ.get('SMTP_TEST_RECIPIENT', 'ja4629866@gmail.com')
ADMIN_EMAIL = getattr(settings, 'ADMIN_EMAIL', settings.DEFAULT_FROM_EMAIL)
FROM = getattr(settings, 'DEFAULT_FROM_EMAIL', os.environ.get('EMAIL_HOST_USER'))

subject = 'SMTP test: django'
plain = 'This is a plain-text body for SMTP test.\nIf you see this, SMTP connection worked.'
html = '<p>This is an <strong>HTML</strong> body for SMTP test.</p>'

print('Using EMAIL_BACKEND =', getattr(settings, 'EMAIL_BACKEND', None))
print('From:', FROM)
print('To (user):', TEST_RECIPIENT)
print('To (admin):', ADMIN_EMAIL)

try:
    # Send to test recipient
    msg = EmailMultiAlternatives(subject=subject, body=plain, from_email=FROM, to=[TEST_RECIPIENT])
    msg.attach_alternative(html, 'text/html')
    msg.send(fail_silently=False)
    print('Test email to user sent (no exception).')

    # Send to admin
    msg2 = EmailMultiAlternatives(subject=f'[ADMIN] {subject}', body=plain, from_email=FROM, to=[ADMIN_EMAIL])
    msg2.attach_alternative(html, 'text/html')
    msg2.send(fail_silently=False)
    print('Admin email sent (no exception).')

except Exception as e:
    print('Error sending email:', repr(e))
    # Print helpful debug info
    import traceback
    traceback.print_exc()
