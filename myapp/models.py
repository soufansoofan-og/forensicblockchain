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
    dob = models.DateField()
    HOSPITAL = models.ForeignKey(Hospital, on_delete=models.CASCADE)

class Lab(models.Model):
    LOGIN = models.ForeignKey(User, on_delete=models.CASCADE)
    HOSPITAL = models.ForeignKey(Hospital, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    licenseno = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    pin = models.CharField(max_length=100)

# class Complaint(models.Model):
#     complaint = models.CharField(max_length=100)
#     date = models.DateField()
#     reply = models.CharField(max_length=100)
#     status = models.CharField(max_length=100)
#     POLICE = models.ForeignKey(Police, on_delete=models.CASCADE)


class Case(models.Model):
    case = models.CharField(max_length=100)
    date = models.DateField()
    details = models.CharField(max_length=500)
    status = models.CharField(max_length=100)
    POLICE = models.ForeignKey(Police, on_delete=models.CASCADE)


class Evidence(models.Model):
    title = models.CharField(max_length=100)
    date = models.DateField()
    files = models.FileField()
    details = models.CharField(max_length=500)
    CASE = models.ForeignKey(Case, on_delete=models.CASCADE)
    tx_hash = models.CharField(max_length=100, null=True, blank=True)
    bc_id = models.IntegerField(null=True, blank=True)
    file_hash = models.CharField(max_length=64, null=True, blank=True)


class Forensicrequest(models.Model):
    POLICE = models.ForeignKey(Police, on_delete=models.CASCADE)
    EVIDENCE = models.ForeignKey(Evidence, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    details = models.CharField(max_length=100)
    date = models.DateField()
    status = models.CharField(max_length=100)

class Assign_Hospital_to_Forensicrequest(models.Model):
    REQUEST = models.ForeignKey(Forensicrequest, on_delete=models.CASCADE)
    HOSPITAL = models.ForeignKey(Hospital, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=100)


class Hospital_Assign_Lab(models.Model):
    ASSIGN = models.ForeignKey(Assign_Hospital_to_Forensicrequest, on_delete=models.CASCADE)
    LAB = models.ForeignKey(Lab, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=100,default='pending')


class Report(models.Model):
    ASSIGN_LAB = models.ForeignKey(Hospital_Assign_Lab, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=100)
    title = models.CharField(max_length=500)
    details = models.CharField(max_length=500)
    report = models.FileField()

class Allocatedreport(models.Model):
    HOSPITAL = models.ForeignKey(Hospital, on_delete=models.CASCADE)
    DOCTOR = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    REPORT = models.ForeignKey(Report, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=100,default='pending')
