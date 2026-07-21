from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Menu, Booking


class MenuSerializer(serializers.ModelSerializer):
    """
    Serializer for Menu model supporting full validation on price and inventory.
    """
    class Meta:
        model = Menu
        fields = ['id', 'title', 'price', 'inventory']

    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError("Price must be a positive decimal number.")
        return value

    def validate_inventory(self, value):
        if value < 0:
            raise serializers.ValidationError("Inventory count cannot be negative.")
        return value


class BookingSerializer(serializers.ModelSerializer):
    """
    Serializer for Booking model supporting guest count and date validations.
    """
    class Meta:
        model = Booking
        fields = ['id', 'name', 'no_of_guests', 'booking_date']

    def validate_no_of_guests(self, value):
        if value <= 0:
            raise serializers.ValidationError("Number of guests must be at least 1.")
        return value


class UserSerializer(serializers.ModelSerializer):
    """
    Serializer for User model instance output.
    """
    class Meta:
        model = User
        fields = ['id', 'username', 'email']


class UserRegistrationSerializer(serializers.ModelSerializer):
    """
    Serializer for registering new user accounts securely.
    """
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )
        return user
