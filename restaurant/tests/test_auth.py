from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from rest_framework.authtoken.models import Token


class AuthenticationTest(TestCase):
    """
    Test suite for User Registration, Token Obtainment, and Bearer/Token Auth.
    """
    def setUp(self):
        self.client = APIClient()

    def test_user_registration(self):
        """
        Test registering a new account via /api/registration/.
        """
        payload = {
            "username": "newuser",
            "email": "newuser@example.com",
            "password": "SecurePassword123!"
        }
        response = self.client.post('/api/registration/', payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('token', response.data)
        self.assertTrue(User.objects.filter(username='newuser').exists())

    def test_obtain_auth_token(self):
        """
        Test retrieving auth token via /api/token/ login endpoint.
        """
        User.objects.create_user(username='existinguser', password='password123')
        payload = {
            "username": "existinguser",
            "password": "password123"
        }
        response = self.client.post('/api/token/', payload)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('token', response.data)

    def test_token_authenticated_api_access(self):
        """
        Test using Token header to access protected endpoints.
        """
        user = User.objects.create_user(username='tokenuser', password='password123')
        token = Token.objects.create(user=user)
        
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + token.key)
        response = self.client.get('/api/bookings/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
