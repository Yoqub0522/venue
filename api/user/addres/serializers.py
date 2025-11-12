from rest_framework import serializers
from apps.addres.models import Region, District, Quarter, Address


class RegionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Region
        fields = ['id', 'name']


class DistrictSerializer(serializers.ModelSerializer):
    class Meta:
        model = District
        fields = ['id', 'name', 'region']


class QuarterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Quarter
        fields = ['id', 'name', 'district']


class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = '__all__'
