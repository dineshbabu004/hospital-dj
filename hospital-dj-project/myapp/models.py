from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.ForeignKey(Department,on_delete=models.CASCADE)
    experience = models.IntegerField(default=0)

class Appointment(models.Model):
    patient_name = models.CharField(max_length=100)
    patient_email = models.EmailField(unique=True)
    doctor = models.ForeignKey(Doctor,on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    message = models.TextField(blank=True)