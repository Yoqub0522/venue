from rest_framework import serializers
from apps.restaurant.models import Restaurant, RestaurantImage  # 🔄 Yangi nom


class RestaurantImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = RestaurantImage  # 🔄 Yangi nom
        fields = ['id', 'image']


class RestaurantSerializer(serializers.ModelSerializer):
    images = RestaurantImageSerializer(many=True, read_only=True)
    owner_name = serializers.CharField(source='owner.username', read_only=True)  # 🔄 Yangi maydon

    class Meta:
        model = Restaurant  # 🔄 Yangi nom
        fields = [
            'id',
            'name',
            'address',
            'capacity',
            'price_per_person',
            'description',  # 🔄 Yangi
            'phone',        # 🔄 Yangi
            'opening_hours', # 🔄 Yangi
            'main_image',
            'images',
            'owner',
            'owner_name',   # 🔄 Yangi
            'created_at',
        ]
        read_only_fields = ['owner', 'created_at']  # 🔄 Owner ni read-only qilish

    def validate_capacity(self, value):
        if value < 1:
            raise serializers.ValidationError("Sig'im 1 dan kichik bo'lishi mumkin emas!")
        return value

    def validate_price_per_person(self, value):
        if value < 0:
            raise serializers.ValidationError("Narx manfiy bo'lishi mumkin emas!")
        return value