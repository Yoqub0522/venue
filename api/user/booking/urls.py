from django.urls import path
from api.user.booking import views

urlpatterns = [
    path('create/', views.BookingCreateView.as_view(), name='booking-create'),
    path('my-bookings/', views.UserBookingsListView.as_view(), name='user-bookings'),
]