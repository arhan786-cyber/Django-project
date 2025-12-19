import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project10.settings')
import django
django.setup()
from django.test import Client
from contactApp.models import Contact

c = Client()
resp = c.post('/contact/', {'name':'mohammed arhan', 'email':'ja4629866@gmail.com', 'subject':'django', 'message':'xyz'}, follow=True)
print('Response status:', resp.status_code)
print('Redirect chain:', resp.redirect_chain)
latest = Contact.objects.order_by('-created_at').values('name','email','subject','message').first()
print('Latest contact saved:', latest)
