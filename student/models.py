from django.db import models

# Create your models here.
class students(models.Model):
    name =models.CharField(max_length=50)
    age=models.IntegerField()
    department=models.CharField()
    def __str__(self):
        return self.name
