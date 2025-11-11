from django.contrib import admin

from apps.restaurant.models import Restaurant, RestaurantImage

admin.site.register(Restaurant)
admin.site.register(RestaurantImage)