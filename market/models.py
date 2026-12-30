from django.db import models

class Price(models.Model):
  symbol = models.CharField(max_length=10)
  date = models.DateField()
  close = models.DecimalField(max_digits=12, decimal_places=4)
  fetched = models.DateField(auto_now=True)

  class Meta:
    constraints = [
      models.UniqueConstraint(fields=['symbol','date'], name="one_price_per_day")
    ]