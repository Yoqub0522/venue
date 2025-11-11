from django.urls import path
from api.user.restaurant import views

urlpatterns = [
    path('', views.RestaurantListView.as_view(), name='restaurant-list'),
]