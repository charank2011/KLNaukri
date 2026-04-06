from django.db import models

# Create your models here.

class Employerdetails(models.Model):
    empid = models.CharField(max_length=10, primary_key=True)
    empname = models.CharField(max_length=50)
    emploc = models.CharField(max_length=50)
    empphone = models.CharField(max_length=50)
    empemail = models.CharField(max_length=50)

    def __str__(self):
        return self.empname
