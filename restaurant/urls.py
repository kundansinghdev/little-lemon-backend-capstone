from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'tables', views.BookingViewSet, basename='booking-tables')

urlpatterns = [
    # Static view route
    path('', views.index, name='restaurant-index'),

    # Menu API Endpoints
    path('menu/', views.MenuItemsView.as_view(), name='menu-list'),
    path('menu/<int:pk>/', views.SingleMenuItemView.as_view(), name='menu-detail'),

    # Booking API Endpoints
    path('bookings/', views.BookingListView.as_view(), name='booking-list'),
    path('bookings/<int:pk>/', views.SingleBookingView.as_view(), name='booking-detail'),

    # DRF Router Table Booking Endpoint
    path('booking/', include(router.urls)),
]
