from django.db import models

from django.db import models

class Inquiry(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.IntegerField(max_length=10)
    destination = models.CharField(max_length=100)
    travelers = models.IntegerField(default=1)
    budget = models.CharField(max_length=50, blank=True)
    travel_dates = models.CharField(max_length=100, blank=True)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} → {self.destination}"
