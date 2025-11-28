import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'library_system.settings')
django.setup()

from django.contrib.auth.models import User

if not User.objects.filter(username='user').exists():
    User.objects.create_user('user', 'user@example.com', 'userpass')
    print("User 'user' created")
else:
    u = User.objects.get(username='user')
    u.set_password('userpass')
    u.save()
    print("User 'user' password updated")
