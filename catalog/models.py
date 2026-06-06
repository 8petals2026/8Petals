from django.db import models

# Create your models here.
from django.db import models

class Product(models.Model):

    CATEGORY_CHOICES = [
        ('bouquet', 'Bouquet'),
        ('hamper', 'Gift Hamper'),
        ('crochet', 'Crochet'),
    ]

    name = models.CharField(max_length=200)

    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES
    )

    description = models.TextField()

    image = models.ImageField(
        upload_to='products/'
    )

    # Future Use
    # price = models.DecimalField(
    #     max_digits=10,
    #     decimal_places=2
    # )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name