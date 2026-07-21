from django.test import TestCase
from django.utils import timezone
from restaurant.models import Menu, Booking


class MenuTest(TestCase):
    """
    Unit test class for Menu model string representation and fields.
    """
    def test_get_item(self):
        item = Menu.objects.create(title="IceCream", price=80.00, inventory=100)
        self.assertEqual(str(item), "IceCream : 80.0")

    def test_create_menu_item_validation(self):
        item = Menu.objects.create(title="Greek Salad", price=12.99, inventory=25)
        self.assertEqual(item.title, "Greek Salad")
        self.assertEqual(float(item.price), 12.99)
        self.assertEqual(item.inventory, 25)


class BookingTest(TestCase):
    """
    Unit test class for Booking model.
    """
    def test_create_booking(self):
        booking_time = timezone.now()
        booking = Booking.objects.create(
            name="John Doe",
            no_of_guests=4,
            booking_date=booking_time
        )
        self.assertEqual(booking.name, "John Doe")
        self.assertEqual(booking.no_of_guests, 4)
        self.assertIn("John Doe - Guests: 4", str(booking))
