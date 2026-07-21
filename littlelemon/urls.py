"""
URL configuration for littlelemon project.
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework.authtoken.views import obtain_auth_token
from restaurant.views import index, UserRegistrationView

urlpatterns = [
    # Admin Interface
    path('admin/', admin.site.urls),

    # Static Web Pages (HTML templates)
    path('', index, name='index'),

    # Restaurant REST APIs (Menu & Booking)
    path('restaurant/', include('restaurant.urls')),
    path('api/', include('restaurant.urls')),

    # Djoser Authentication & User Management
    path('auth/', include('djoser.urls')),
    path('auth/', include('djoser.urls.authtoken')),

    # Coursera Specific Auth Aliases
    path('api/registration/', UserRegistrationView.as_view(), name='api-registration'),
    path('api/token/', obtain_auth_token, name='api-token'),
    path('api-token-auth/', obtain_auth_token, name='api_token_auth'),
]
