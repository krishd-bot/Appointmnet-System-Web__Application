from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=50)
    speclization = models.CharField(max_length=100)
    experience = models.IntegerField()
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} - {self.speclization}"