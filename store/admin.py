from django.contrib import admin
from .models import Service, Booking, Category, Profile

class BookingInline(admin.TabularInline):
    model = Booking
    extra = 0
    readonly_fields = ('customer', 'start_time', 'end_time')

class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'provider', 'price', 'duration_minutes', 'is_active']
    list_filter = ['category', 'is_active']
    search_fields = ['name', 'description', 'provider__username']

class BookingAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer', 'service', 'start_time', 'status']
    list_filter = ['status', 'start_time']
    search_fields = ['customer__username', 'service__name']

class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'role', 'phone']
    list_filter = ['role']

admin.site.register(Service, ServiceAdmin)
admin.site.register(Booking, BookingAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Profile, ProfileAdmin)
