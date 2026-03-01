from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Service, Booking, Category, Profile
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.utils import timezone
import datetime

def service_list(request):
    category_id = request.GET.get('category')
    search_query = request.GET.get('search')
    categories = Category.objects.all()
    
    services_list = Service.objects.filter(is_active=True).order_by('-id')
    
    if category_id:
        services_list = services_list.filter(category_id=category_id)
    
    if search_query:
        services_list = services_list.filter(
            Q(name__icontains=search_query) | 
            Q(description__icontains=search_query)
        )
        
    paginator = Paginator(services_list, 12)
    page_number = request.GET.get('page')
    services = paginator.get_page(page_number)
    
    return render(request, 'service_list.html', {
        'services': services,
        'categories': categories,
        'selected_category': int(category_id) if category_id and category_id.isdigit() else None,
        'search_query': search_query
    })

@login_required(login_url='login')
def book_service(request, service_id):
    service = get_object_or_404(Service, id=service_id)
    if request.method == 'POST':
        date_str = request.POST.get('date')
        time_str = request.POST.get('time')
        notes = request.POST.get('notes')
        
        try:
            start_time = timezone.make_aware(datetime.datetime.strptime(f"{date_str} {time_str}", '%Y-%m-%d %H:%M'))
            
            booking = Booking(
                customer=request.user,
                service=service,
                start_time=start_time,
                notes=notes
            )
            booking.full_clean()
            booking.save()
            messages.success(request, f"Booking for {service.name} requested successfully!")
            return redirect('my_bookings')
        except Exception as e:
            messages.error(request, str(e).replace("['", "").replace("']", ""))
            
    return render(request, 'book_service.html', {
        'service': service,
        'today': timezone.now()
    })

@login_required(login_url='login')
def my_bookings(request):
    bookings = Booking.objects.filter(customer=request.user).order_by('-created_at')
    return render(request, 'my_bookings.html', {'bookings': bookings})

@login_required(login_url='login')
def provider_dashboard(request):
    if not hasattr(request.user, 'profile') or request.user.profile.role != 'provider':
        messages.error(request, "Access denied. Only service providers can view this dashboard.")
        return redirect('home')
    
    my_services = Service.objects.filter(provider=request.user)
    incoming_bookings = Booking.objects.filter(service__provider=request.user).order_by('-created_at')
    
    return render(request, 'provider_dashboard.html', {
        'my_services': my_services,
        'bookings': incoming_bookings
    })

@login_required(login_url='login')
def update_booking_status(request, booking_id, status):
    booking = get_object_or_get_404(Booking, id=booking_id, service__provider=request.user)
    if status in ['confirmed', 'cancelled', 'completed']:
        booking.status = status
        booking.save()
        messages.success(request, f"Booking #{booking.id} updated to {status}.")
    return redirect('provider_dashboard')

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        role = request.POST.get('role', 'customer')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return render(request, 'register.html')

        user = User.objects.create_user(username=username, email=email, password=password)
        Profile.objects.create(user=user, role=role)
        login(request, user)
        messages.success(request, "Registration successful!")
        return redirect('home')
    
    return render(request, 'register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {username}!")
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password")
    
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('home')
