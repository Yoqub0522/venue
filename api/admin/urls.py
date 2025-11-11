from django.urls import path, include

urlpatterns = [

    path('contact/',include('api.admin.contact.urls')),
]
