import uuid
from django.db import models
from django.core.exceptions import ValidationError
from django.db.models import CASCADE

from apps.addres.models import Address
from apps.user.models import User


class Restaurant(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    owner = models.ForeignKey(User,on_delete=models.CASCADE,related_name='restaurant',verbose_name="Egasi")
    name = models.CharField(max_length=255, verbose_name="Restoran nomi")
    address = models.ForeignKey(Address, blank=True, null=True, on_delete=models.SET_NULL)
    capacity = models.PositiveIntegerField(verbose_name="Sig‘imi (odamlar soni)")
    price_per_person = models.PositiveIntegerField(verbose_name="Narx (kishi boshiga)")
    description = models.TextField(verbose_name="Tavsif", blank=True)
    phone = models.CharField(max_length=20, verbose_name="Telefon", blank=True)
    opening_hours = models.CharField(max_length=100, verbose_name="Ish vaqtlari", default="09:00-23:00")
    main_image = models.ImageField(upload_to='restaurant/', null=True,blank=True,verbose_name="Asosiy rasm")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Qo‘shilgan sana")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="O‘zgartirilgan sana")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Restoran"
        verbose_name_plural = "Restoranlar"
        ordering = ['-created_at']
        db_table = 'Restoran'




class RestaurantImage(models.Model):

    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name='images',
        verbose_name="Restoran"
    )
    image = models.ImageField(upload_to='restaurant/gallery/', verbose_name="Rasm")

    def __str__(self):
        return f"{self.restaurant.name} rasmi"

    class Meta:
        verbose_name = "Restoran rasmi"
        verbose_name_plural = "Restoran rasmlari"
        db_table = 'Restoran rasmlari'