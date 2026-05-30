from django.db import models
from app.models import *

# Create your models here.
class School(models.Model):
    School_Name=models.CharField(max_length=100)
    School_location=models.CharField(max_length=100)
