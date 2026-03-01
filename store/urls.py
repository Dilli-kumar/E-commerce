from django.urls import path
from . import views

urlpatterns = [
    path('', views.service_list, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('service/<int:service_id>/book/', views.book_service, name='book_service'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('provider/dashboard/', views.provider_dashboard, name='provider_dashboard'),
    path('booking/<int:booking_id>/update/<str:status>/', views.update_booking_status, name='update_booking_status'),
]
