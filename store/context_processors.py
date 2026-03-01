from .models import Booking

def booking_count(request):
    if request.user.is_authenticated:
        # Show count of pending/confirmed bookings for the user
        count = Booking.objects.filter(customer=request.user, status__in=['pending', 'confirmed']).count()
    else:
        count = 0
    return {'booking_count': count}
