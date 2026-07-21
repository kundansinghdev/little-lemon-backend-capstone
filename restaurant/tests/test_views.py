from django.test import TestCase
from django.contrib.auth.models import User
from django.utils import timezone
from rest_framework.test import APIClient
from rest_framework import status
from restaurant.models import Menu, Booking
from restaurant.serializers import MenuSerializer


class MenuViewsTest(TestCase):
    """
    Test suite for Menu REST API endpoints.
    """
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='password123')
        self.item1 = Menu.objects.create(title="Greek Salad", price=12.99, inventory=20)
        self.item2 = Menu.objects.create(title="Bruschetta", price=8.99, inventory=15)
        self.item3 = Menu.objects.create(title="IceCream", price=5.00, inventory=50)

    def test_getall(self):
        """
        Verify that GET /api/menu/ retrieves all menu objects.
        """
        response = self.client.get('/api/menu/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Handle paginated or direct list response
        results = response.data['results'] if 'results' in response.data else response.data
        self.assertEqual(len(results), 3)

    def test_get_single_item(self):
        """
        Verify GET /api/menu/<id>/ retrieves single item.
        """
        response = self.client.get(f'/api/menu/{self.item1.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], "Greek Salad")

    def test_create_menu_unauthenticated(self):
        """
        Verify POST /api/menu/ fails without authentication.
        """
        payload = {"title": "Pizza", "price": 14.50, "inventory": 10}
        response = self.client.post('/api/menu/', payload)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_menu_authenticated(self):
        """
        Verify POST /api/menu/ succeeds when authenticated.
        """
        self.client.force_authenticate(user=self.user)
        payload = {"title": "Pizza", "price": 14.50, "inventory": 10}
        response = self.client.post('/api/menu/', payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['title'], "Pizza")


class BookingViewsTest(TestCase):
    """
    Test suite for Table Booking REST API endpoints.
    """
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='bookinguser', password='password123')

    def test_get_bookings_unauthenticated(self):
        """
        Verify GET /api/bookings/ fails for anonymous users.
        """
        response = self.client.get('/api/bookings/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_booking_authenticated(self):
        """
        Verify POST /api/bookings/ creates a table reservation when authenticated.
        """
        self.client.force_authenticate(user=self.user)
        booking_data = {
            "name": "Jane Smith",
            "no_of_guests": 3,
            "booking_date": "2026-08-01T19:00:00Z"
        }
        response = self.client.post('/api/bookings/', booking_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['name'], "Jane Smith")
        self.assertEqual(response.data['no_of_guests'], 3)
