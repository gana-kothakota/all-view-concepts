from django.db import models

class emplyee(models.Model):
    emp_id=models.IntegerField()
    name=models.CharField()
    desig=models.CharField()

    def __str__(self):
        return self.name
