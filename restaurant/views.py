from django.shortcuts import render
from rest_framework import generics, viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAuthenticatedOrReadOnly
from rest_framework.authtoken.models import Token
from django.contrib.auth.models import User

from .models import Menu, Booking
from .serializers import MenuSerializer, BookingSerializer, UserRegistrationSerializer, UserSerializer
from .permissions import IsAdminOrReadOnly, IsAuthenticatedUser


def index(request):
    """
    Renders the static HTML homepage using Django template engine.
    """
    return render(request, 'index.html', {})


class MenuItemsView(generics.ListCreateAPIView):
    """
    API view to list all menu items (GET) or create a new menu item (POST).
    - Anonymous users: Read-only (GET).
    - Authenticated users: Create (POST).
    """
    queryset = Menu.objects.all().order_by('id')
    serializer_class = MenuSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    search_fields = ['title']

    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(title__icontains=search)
        return queryset


class SingleMenuItemView(generics.RetrieveUpdateDestroyAPIView):
    """
    API view to retrieve (GET), update (PUT/PATCH), or delete (DELETE) a single menu item.
    """
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class BookingViewSet(viewsets.ModelViewSet):
    """
    ViewSet for table bookings. Requires authentication for all operations.
    """
    queryset = Booking.objects.all().order_by('id')
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]


class BookingListView(generics.ListCreateAPIView):
    """
    Class-based view for table bookings list and creation.
    """
    queryset = Booking.objects.all().order_by('id')
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]


class SingleBookingView(generics.RetrieveUpdateDestroyAPIView):
    """
    Class-based view for retrieving, updating, or deleting a specific table booking.
    """
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]


class UserRegistrationView(generics.CreateAPIView):
    """
    API view for registering a new user account. Returns user data and Auth Token upon creation.
    """
    serializer_class = UserRegistrationSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        token, _ = Token.objects.get_or_create(user=user)
        return Response({
            'user': UserSerializer(user).data,
            'token': token.key,
            'message': 'User registered successfully.'
        }, status=status.HTTP_201_CREATED)
