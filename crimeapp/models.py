from django.db import models
class CrimeReport(models.Model):
    STATUS_CHOICES = [
    ('Pending', 'Pending'),
    ('Resolved', 'Resolved'),
]
    name=models.CharField(max_length=100)
    crime_type=models.CharField(max_length=50)
    location=models.CharField(max_length=100)
    description=models.TextField()
    status=models.CharField(max_length=20, choices=STATUS_CHOICES,
    default="Pending")
def __str__(self):
    return self.name



# Create your models here.
