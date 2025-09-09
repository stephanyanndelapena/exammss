from django.db import models

# Create your models here.
class StudentRecord(models.Model):
    student_id = models.CharField(max_length=100)
    full_name = models.CharField(max_length=100)
    course = models.CharField(max_length=20)
    year_level = models.CharField(max_length=20)
    date_registered = models.DateField()
    
    def __str__(self):
        return self.full_name