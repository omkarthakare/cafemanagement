from django.db import models


class MenuItem(models.Model):
    """Represents a cafe menu item with price and Veg/Non-Veg type."""

    DIET_VEG = 'VEG'
    DIET_NON_VEG = 'NON_VEG'
    DIET_CHOICES = [
        (DIET_VEG, 'Veg'),
        (DIET_NON_VEG, 'Non-Veg'),
    ]

    CATEGORY_CHOICES = [
        ('BEVERAGE', 'Beverage'),
        ('SNACK', 'Snack'),
        ('MEAL', 'Meal'),
        ('DESSERT', 'Dessert'),
    ]

    name = models.CharField(max_length=120)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    diet_type = models.CharField(
        max_length=10,
        choices=DIET_CHOICES,
        default=DIET_VEG,
    )
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default='BEVERAGE',
    )
    description = models.TextField(blank=True)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['category', 'name']

    def __str__(self):
        return f"{self.name} ({self.get_diet_type_display()}) - ₹{self.price}"


class CafeOrder(models.Model):
    """Represents a customer order for a cafe menu item."""

    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('PREPARING', 'Preparing'),
        ('SERVED', 'Served'),
        ('PAID', 'Paid'),
    ]

    customer_name = models.CharField(max_length=100)
    table_number = models.PositiveIntegerField(default=1)
    menu_item = models.ForeignKey(
        MenuItem,
        on_delete=models.CASCADE,
        related_name='orders',
    )
    quantity = models.PositiveIntegerField(default=1)
    status = models.CharField(
        max_length=15,
        choices=STATUS_CHOICES,
        default='PENDING',
    )
    ordered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-ordered_at']

    @property
    def total_price(self):
        return self.menu_item.price * self.quantity

    def __str__(self):
        return f"Order #{self.pk} - {self.customer_name} ({self.menu_item.name} x{self.quantity})"
