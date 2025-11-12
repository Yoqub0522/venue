from django.contrib import admin
from .models import Restaurant, RestaurantImage


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'owner',
        'address',
        'capacity',
        'price_per_person',
        'phone',
        'opening_hours',
        'created_at',
        'updated_at',
    )
    list_filter = (
        'created_at',
        'updated_at',
        'address',
        'owner',
    )
    search_fields = (
        'name',
        'description',
        'phone',
        'owner__username',
        'address__region__name',
        'address__district__name',
    )
    ordering = ('-created_at',)
    list_per_page = 25


    def main_image_tag(self, obj):
        if obj.main_image:
            return f'<img src="{obj.main_image.url}" width="80" height="60" style="object-fit:cover;" />'
        return "Rasm yo‘q"
    main_image_tag.allow_tags = True
    main_image_tag.short_description = "Asosiy rasm"

    readonly_fields = ('created_at', 'updated_at')


@admin.register(RestaurantImage)
class RestaurantImageAdmin(admin.ModelAdmin):
    list_display = ('restaurant', 'image_preview')
    list_filter = ('restaurant',)
    search_fields = ('restaurant__name',)
    list_per_page = 20

    def image_preview(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" width="80" height="60" style="object-fit:cover;" />'
        return "Rasm yo‘q"
    image_preview.allow_tags = True
    image_preview.short_description = "Rasm"
