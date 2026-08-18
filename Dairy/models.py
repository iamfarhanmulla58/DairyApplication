from django.db import models


class MilkCollectionRecord(models.Model):
    SHIFT_CHOICES = [
        ('Morning', 'Morning'),
        ('Night', 'Night'),
    ]

    ANIMAL_CHOICES = [
        ('Cow', 'Cow'),
        ('Buffalo', 'Buffalo'),
    ]

    farmer_id = models.CharField(max_length=50)
    farmer_name = models.CharField(max_length=120)
    animal_type = models.CharField(max_length=20, choices=ANIMAL_CHOICES, default='Cow')
    shift = models.CharField(max_length=20, choices=SHIFT_CHOICES, default='Morning')
    collection_date = models.DateField()
    milk_liters = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    fat = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    snf = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    rate_per_liter = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_bill = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('farmer_id', 'collection_date', 'shift')

    def save(self, *args, **kwargs):
        self.total_bill = self.milk_liters * self.rate_per_liter
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.farmer_id} - {self.farmer_name} ({self.animal_type})"
