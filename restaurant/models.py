from django.db import models


class Menu(models.Model):
    """
    Model representing menu items available at Little Lemon Restaurant.
    """
    title = models.CharField(max_length=255, db_index=True, help_text="Title of the menu item")
    price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Price of the item in USD")
    inventory = models.SmallIntegerField(default=50, help_text="Available stock count")

    class Meta:
        verbose_name = "Menu Item"
        verbose_name_plural = "Menu Items"
        ordering = ['title']

    def __str__(self):
        return f'{self.title} : {str(self.price)}'


class Booking(models.Model):
    """
    Model representing table reservations made by customers.
    """
    name = models.CharField(max_length=255, help_text="Customer name for the reservation")
    no_of_guests = models.SmallIntegerField(default=1, help_text="Number of guests attending")
    booking_date = models.DateTimeField(db_index=True, help_text="Reservation date and time")

    class Meta:
        verbose_name = "Booking"
        verbose_name_plural = "Bookings"
        ordering = ['booking_date']

    def __str__(self):
        return f'{self.name} - Guests: {self.no_of_guests} on {self.booking_date.strftime("%Y-%m-%d %H:%M")}'
