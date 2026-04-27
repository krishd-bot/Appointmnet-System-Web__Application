from django.db import models
from apps.doctors.models import Doctor
from django.contrib.auth.models import User

class Appointment(models.Model):
    patient_name = models.CharField(max_length=50)
    age = models.IntegerField()
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    appointed_doctor  = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=20, default='pending')

    def __str__(self):
        return f"{self.patient_name} - {self.appointed_doctor } - {self.date} - {self.time}"
