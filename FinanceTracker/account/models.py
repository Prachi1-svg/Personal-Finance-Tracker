from django.db import models

# Create your models here.

from django.db import models

class Finance(models.Model):
    income = models.DecimalField(max_digits=10, decimal_places=2)
    rent = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    grocery = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    shopping = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)   # add
    traveling = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True) # add
    light_bill = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True) # add
    others = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return f"Finance Record - Income: {self.income}"
