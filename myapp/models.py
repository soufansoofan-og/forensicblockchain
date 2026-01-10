from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Police(models.Model):
    LOGIN = models.ForeignKey(User,on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    gender = models.CharField(max_length=100)
    dob = models.DateField()
    photo = models.FileField()

class Hospital(models.Model):
    LOGIN = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    post = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    licenseno = models.CharField(max_length=100)

class Doctor(models.Model):
    LOGIN = models.ForeignKey(User,on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    image = models.FileField()
    specialization = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    qualification = models.CharField(max_length=100)
    gender = models.CharField(max_length=100)
    HOSPITAL = models.ForeignKey(Hospital, on_delete=models.CASCADE)

class Lab(models.Model):
    LOGIN = models.ForeignKey(User, on_delete=models.CASCADE)
    HOSPITAL = models.ForeignKey(Hospital, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    licenseno = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    pin = models.CharField(max_length=100)

class Complaint(models.Model):
    complaint = models.CharField(max_length=100)
    date = models.DateField
    reply = models.CharField(max_length=100)
    status = models.CharField(max_length=100)
    POLICE = models.ForeignKey(Police, on_delete=models.CASCADE)

class Forensicrequest(models.Model):
    POLICE = models.ForeignKey(Police, on_delete=models.CASCADE)
    request = models.CharField(max_length=100)
    date = models.DateField
    status = models.CharField(max_length=100)
    LAB = models.ForeignKey(Lab, on_delete=models.CASCADE)

class Report(models.Model):
    LAB = models.ForeignKey(Lab, on_delete=models.CASCADE)
    FORENSICREQUEST = models.ForeignKey(Forensicrequest, on_delete=models.CASCADE)
    date = models.DateField
    status = models.CharField(max_length=100)
    details = models.CharField(max_length=100)

class Allocatedreport(models.Model):
    HOSPITAL = models.ForeignKey(Hospital, on_delete=models.CASCADE)
    DOCTOR = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    REPORT = models.ForeignKey(Report, on_delete=models.CASCADE)
    date = models.DateField
    status = models.CharField(max_length=100)
