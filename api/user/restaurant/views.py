from rest_framework import generics
from apps.restaurant.models import Restaurant  # 🔄 Yangi nom
from api.user.restaurant.serializers import RestaurantSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi


class RestaurantListView(generics.ListAPIView):  # 🔄 Soddalashtirildi
    """
    Bo'sh restoranlar ro'yxatini olish.
    set_date parametri orqali ma'lum sanada band bo'lmagan restoranlarni filterlash mumkin.
    """
    serializer_class = RestaurantSerializer

    def get_queryset(self):
        queryset = Restaurant.objects.all().order_by('-created_at')

        set_date = self.request.query_params.get('set_date')
        if set_date:
            # 🔄 To'g'ri filter - faqat band qilingan restoranlarni olib tashlash
            from apps.booking.models import Booking
            booked_restaurants = Booking.objects.filter(
                event_date=set_date,
                status__in=['pending', 'confirmed']  # Faqat faol bronlar
            ).values_list('restaurant_id', flat=True)  # 🔄 Yangi nom

            queryset = queryset.exclude(id__in=booked_restaurants)

        return queryset

    @swagger_auto_schema(
        manual_parameters=[
            openapi.Parameter(
                'set_date',
                openapi.IN_QUERY,
                description="Filtrlash uchun sana (format: YYYY-MM-DD)",
                type=openapi.TYPE_STRING,
                example="2025-11-07"
            )
        ],
        operation_description="Bo'sh Restoranlar ro'yxatini olish. `set_date` orqali sanaga qarab filterlash mumkin."
    )
    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)


class RestaurantDetailView(generics.RetrieveAPIView):
    """Restoran ma'lumotlarini olish"""
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer