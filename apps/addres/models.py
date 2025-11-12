from django.db import models


class Region(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class District(models.Model):
    id = models.IntegerField(primary_key=True)
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='districts')
    name = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.name} ({self.region.name})"


class Quarter(models.Model):
    id = models.IntegerField(primary_key=True)
    district = models.ForeignKey(District, on_delete=models.CASCADE, related_name='quarters')
    name = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.name} ({self.district.name})"


class Address(models.Model):
    region = models.ForeignKey(Region, on_delete=models.SET_NULL, null=True)
    district = models.ForeignKey(District, on_delete=models.SET_NULL, null=True)
    quarter = models.ForeignKey(Quarter, on_delete=models.SET_NULL, null=True, blank=True)
    street = models.CharField(max_length=255, blank=True, null=True)
    house_number = models.CharField(max_length=20, blank=True, null=True)
    lat=models.FloatField(max_length=10,blank=True,null=True)
    long=models.FloatField(max_length=10,blank=True,null=True)

    def __str__(self):
        return f"{self.region} / {self.district} / {self.quarter or ''}"
