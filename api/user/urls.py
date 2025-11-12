from django.urls import path, include


urlpatterns = [
    # path('login/', include('api.user.login.urls')),
    path('booking/', include('api.user.booking.urls')),
    path('restaurant/', include('api.user.restaurant.urls')),
    # path('register/', include('api.user.register.urls')),
    path('contact/',include('api.user.contact.urls')),
    path('auth/',include('api.user.auth.urls')),
    path('addres/',include('api.user.addres.urls')),
]
