from rest_framework import serializers
from apps.booking.models import Booking
from apps.restaurant.models import Restaurant  # 🔄 Yangi nom


class BookingSerializer(serializers.ModelSerializer):
    user = serializers.HiddenField(default=serializers.CurrentUserDefault())
    restaurant_name = serializers.CharField(source='restaurant.name', read_only=True)  # 🔄 Yangi
    user_name = serializers.CharField(source='user.username', read_only=True)  # 🔄 Yangi

    class Meta:
        model = Booking
        fields = [
            'id',
            'restaurant',  # 🔄 Yangi nom
            'restaurant_name',  # 🔄 Yangi
            'user',
            'user_name',  # 🔄 Yangi
            'event_date',  # 🔄 To'g'ri nom
            'guests_count',  # 🔄 To'g'ri nom
            'total_price',
            'status',
            'special_requests',  # 🔄 Yangi
            'contact_phone',  # 🔄 Yangi
            'created_at'
        ]
        read_only_fields = ['id', 'total_price', 'status', 'created_at']

    def validate_guests_count(self, value):
        restaurant_id = self.initial_data.get('restaurant')  # 🔄 Yangi nom
        if not restaurant_id:
            raise serializers.ValidationError("Restoran belgilanmagan!")

        try:
            restaurant = Restaurant.objects.get(id=restaurant_id)  # 🔄 Yangi nom
        except Restaurant.DoesNotExist:  # 🔄 Yangi nom
            raise serializers.ValidationError("Bunday restoran mavjud emas!")

        if value > restaurant.capacity:  # 🔄 To'g'ri maydon nomi
            raise serializers.ValidationError(
                f"Restoran maksimal {restaurant.capacity} kishini sig'dira oladi!"
            )

        if value < 1:
            raise serializers.ValidationError("Mehmonlar soni 1 dan kam bo'lishi mumkin emas!")

        return value

    def validate_event_date(self, value):
        from django.utils import timezone
        if value < timezone.now().date():
            raise serializers.ValidationError("O'tgan sanaga bron qilib bo'lmaydi!")
        return value