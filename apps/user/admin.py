from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.html import format_html
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    # Admin ro‘yxatda chiqadigan ustunlar
    list_display = (
        'email',
        'username',
        'role',
        'is_verified_display',
        'is_active',
        'is_staff',
        'date_joined',
    )

    # Filtrlar
    list_filter = (
        'role',
        'is_verified',
        'is_active',
        'is_staff',
        'date_joined',
    )

    # Qidiruv uchun maydonlar
    search_fields = (
        'email',
        'username',
        'phone_number',
    )

    # Buyurtma tartibi
    ordering = ('-date_joined',)

    # Faqat o‘qish uchun
    readonly_fields = ('last_login', 'date_joined', 'code_expires_at')

    # Har bir foydalanuvchini tahrir qilish sahifasi tuzilishi
    fieldsets = (
        ('Asosiy maʼlumotlar', {
            'fields': (
                'email',
                'username',
                'password',
                'role',
                'is_active',
                'is_staff',
                'is_superuser',
            )
        }),
        ('Shaxsiy maʼlumotlar', {
            'fields': (
                'birth_date',
                'phone_number',
                'is_verified',
            ),
        }),
        ('Tasdiqlash kodi', {
            'fields': (
                'phone_code',
                'code_expires_at',
            ),
            'classes': ('collapse',),
        }),
        ('Muhim sanalar', {
            'fields': ('last_login', 'date_joined'),
        }),
    )

    # Superuser yaratish sahifasidagi maydonlar
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': (
                'email',
                'username',
                'password1',
                'password2',
                'role',
                'is_staff',
                'is_superuser',
                'is_active',
            ),
        }),
    )

    # ✅ Rangli "tasdiqlangan" belgisi
    def is_verified_display(self, obj):
        if obj.is_verified:
            return format_html('<span style="color: green; font-weight: 600;">Ha</span>')
        return format_html('<span style="color: red;">Yo‘q</span>')
    is_verified_display.short_description = "Telefon tasdiqlanganmi"
