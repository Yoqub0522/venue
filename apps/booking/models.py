import uuid
from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone
from apps.user.models import User
from apps.restaurant.models import Restaurant  # 🔄 Yangi nom


class Booking(models.Model):
    """
    Restoran bronlash modeli.
    Foydalanuvchi ma'lum bir sanada restoran band qiladi.
    """

    STATUS_CHOICES = (
        ('pending', 'Kutilmoqda'),
        ('confirmed', 'Tasdiqlangan'),
        ('cancelled', 'Bekor qilingan'),
        ('completed', 'Yakunlangan'),  # 🔄 Yangi status
    )

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="bookings",
        verbose_name="Buyurtmachi"
    )
    restaurant = models.ForeignKey(  # 🔄 Nomi o'zgartirildi
        Restaurant,
        on_delete=models.CASCADE,
        related_name="bookings",
        verbose_name="Restoran"
    )
    event_date = models.DateField(verbose_name="To'g'i sanasi")
    guests_count = models.PositiveIntegerField(verbose_name="Odamlar soni")
    total_price = models.PositiveIntegerField(editable=False, verbose_name="Umumiy narx")

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        verbose_name="Holati"
    )

    # 🔄 YANGI MAYDONLAR
    special_requests = models.TextField(verbose_name="Maxsus so'rovlar", blank=True)
    contact_phone = models.CharField(max_length=20, verbose_name="Aloqa telefoni", blank=True)

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Bron yaratilgan sana")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="O'zgartirilgan sana")

    class Meta:
        verbose_name = "Bron"
        verbose_name_plural = "Bronlar"
        ordering = ['-created_at']
        unique_together = ('restaurant', 'event_date')  # 🔄 Yangi nom

    def __str__(self):
        return f"{self.restaurant.name} - {self.user.username} ({self.event_date})"

    def clean(self):
        """
        Tekshiruv:
        - Agar restoran shu sanada allaqachon band qilingan bo'lsa, xatolik qaytar.
        - Sana bugundan oldin bo'lmasligi kerak.
        """
        # Faqat faol bronlarni tekshirish
        already_booked = Booking.objects.filter(
            restaurant=self.restaurant,
            event_date=self.event_date,
            status__in=['pending', 'confirmed']  # 🔄 Faqat faol bronlar
        ).exclude(id=self.id)

        if already_booked.exists():
            raise ValidationError(
                f"{self.restaurant.name} restorani {self.event_date} sanasida allaqachon band qilingan!"
            )

        # Odamlar soni restoranning sig'imidan oshmasin
        if self.guests_count > self.restaurant.capacity:
            raise ValidationError(
                f"{self.restaurant.name} maksimal {self.restaurant.capacity} kishini sig'dira oladi!"
            )

        # Sana bugundan oldin bo'lmasligi kerak
        if self.event_date < timezone.now().date():
            raise ValidationError("O'tgan sanaga bron qilib bo'lmaydi!")

    def save(self, *args, **kwargs):
        # Validatsiya chaqiriladi
        self.full_clean()

        # Narxni avtomatik hisoblaymiz
        self.total_price = self.guests_count * self.restaurant.price_per_person

        super().save(*args, **kwargs)

    # 🔄 YANGI METHOD
    @property
    def is_active(self):
        """Bron hali faolmi?"""
        return self.status in ['pending', 'confirmed']