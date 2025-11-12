from django.contrib import admin
from django.utils.html import format_html
from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        'restaurant',
        'user',
        'event_date',
        'guests_count',
        'total_price',
        'colored_status',
        'created_at',
    )
    list_filter = (
        'status',
        'event_date',
        'created_at',
        'restaurant',
    )
    search_fields = (
        'restaurant__name',
        'user__username',
        'user__email',
        'contact_phone',
    )
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at', 'total_price')
    list_per_page = 25

    fieldsets = (
        ("Asosiy ma'lumotlar", {
            'fields': (
                'restaurant',
                'user',
                'event_date',
                'guests_count',
                'total_price',
                'status',
            )
        }),
        ("Qo‘shimcha", {
            'fields': (
                'special_requests',
                'contact_phone',
                'created_at',
                'updated_at',
            ),
            'classes': ('collapse',),
        }),
    )

    # ✅ Rangli status chiqarish
    def colored_status(self, obj):
        color_map = {
            'pending': '#ff9800',      # Orange
            'confirmed': '#4caf50',    # Green
            'cancelled': '#f44336',    # Red
            'completed': '#2196f3',    # Blue
        }
        color = color_map.get(obj.status, '#000000')
        return format_html(
            f'<span style="color: {color}; font-weight: 600;">{obj.get_status_display()}</span>'
        )
    colored_status.short_description = "Holati"

    # ✅ Adminda buyurtma "faol"mi — belgini ko‘rsatish
    def is_active_display(self, obj):
        return obj.is_active
    is_active_display.boolean = True
    is_active_display.short_description = "Faol bron"

