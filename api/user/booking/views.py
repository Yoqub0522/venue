from rest_framework import generics, permissions
from rest_framework.response import Response
from drf_yasg.utils import swagger_auto_schema
from api.user.booking.serializers import BookingSerializer


class BookingCreateView(generics.CreateAPIView):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    @swagger_auto_schema(
        operation_description="Restoranga bron yaratish",
        responses={201: BookingSerializer, 400: "Validatsiya xatosi"}
    )
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)

    def perform_create(self, serializer):
        # Foydalanuvchini avtomatik tayinlash
        serializer.save(user=self.request.user)


class UserBookingsListView(generics.ListAPIView):
    """Foydalanuvchining barcha bronlarini olish"""
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return self.request.user.bookings.all().order_by('-created_at')


class BookingCancelView(generics.UpdateAPIView):
    """Bronni bekor qilish"""
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return self.request.user.bookings.all()

    def perform_update(self, serializer):
        serializer.save(status='cancelled')