import os
import django

# Set up Django environment BEFORE importing models
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

import requests
import random
import time
from django.core.files.base import ContentFile
from django.contrib.auth.models import User
from store.models import Service, Category, Profile

def download_image(url, filename):
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, timeout=10, headers=headers)
        if response.status_code == 200:
            return ContentFile(response.content, name=filename)
    except:
        pass
    return None

def seed_data():
    print("Cleaning up old data...")
    # Order matters due to foreign keys
    from store.models import Booking
    Booking.objects.all().delete()
    Service.objects.all().delete()
    Category.objects.all().delete()
    User.objects.filter(is_superuser=False).delete()
    
    # Create Categories
    categories = [
        "Consultation", "Tech Support", "Education", "Lifestyle", "Maintenance"
    ]
    cat_objs = {}
    for name in categories:
        cat = Category.objects.create(name=name, slug=name.lower().replace(" ", "-"))
        cat_objs[name] = cat

    # Create Service Providers
    providers_info = [
        {"username": "expert_john", "bio": "Senior IT Consultant with 10 years experience."},
        {"username": "tech_repair", "bio": "Specialist in laptop and mobile repairs."},
        {"username": "tutor_sarah", "bio": "Mathematics and Physics tutor for higher secondary."},
    ]
    
    provider_users = []
    for info in providers_info:
        user = User.objects.create_user(username=info['username'], password="password123", email=f"{info['username']}@example.com")
        Profile.objects.create(user=user, role='provider', bio=info['bio'])
        provider_users.append(user)

    # Create Services
    services_data = [
        {
            "name": "Cloud Architecture Consultation",
            "price": 5000.0,
            "duration": 60,
            "cat": "Consultation",
            "provider": provider_users[0],
            "url": "https://images.unsplash.com/photo-1451187580459-43490279c0fa?q=80&w=800&auto=format&fit=crop"
        },
        {
            "name": "Laptop Deep Cleaning & Service",
            "price": 1200.0,
            "duration": 90,
            "cat": "Maintenance",
            "provider": provider_users[1],
            "url": "https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?q=80&w=800&auto=format&fit=crop"
        },
        {
            "name": "Python Programming Masterclass",
            "price": 2500.0,
            "duration": 120,
            "cat": "Education",
            "provider": provider_users[2],
            "url": "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?q=80&w=800&auto=format&fit=crop"
        },
        {
            "name": "Personal Wellness Coaching",
            "price": 3000.0,
            "duration": 45,
            "cat": "Lifestyle",
            "provider": provider_users[0],
            "url": "https://images.unsplash.com/photo-1544367567-0f2fcb009e0b?q=80&w=800&auto=format&fit=crop"
        }
    ]

    for i, data in enumerate(services_data):
        print(f"Adding service: {data['name']}...")
        service = Service.objects.create(
            name=data['name'],
            category=cat_objs[data['cat']],
            provider=data['provider'],
            price=data['price'],
            duration_minutes=data['duration'],
            description=f"Professional {data['name']} by {data['provider'].username}. Expert guidance guaranteed."
        )
        
        img_content = download_image(data['url'], f"svc_{i}.jpg")
        if img_content:
            service.image.save(f"svc_{i}.jpg", img_content)

if __name__ == "__main__":
    seed_data()
    print("Service Seeding Complete!")
