from django.urls import path
from .views import RegionListView, DistrictListView, QuarterListView, AddressCreateView

urlpatterns = [
    path('viloyat/', RegionListView.as_view(), name='region-list'),
    path('tuman/', DistrictListView.as_view(), name='district-list'),
    path('mahalla/', QuarterListView.as_view(), name='quarter-list'),
    path('create/', AddressCreateView.as_view(), name='address-create'),
]
