from django.db import models

# Create your models here.
class StudentUser(models.Model):
    FirstName = models.CharField(max_length=100)
    LastName = models.CharField(max_length=100)
    Email = models.EmailField(max_length=100,unique=True)
    Password = models.CharField(max_length=100)
    regDate =models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.FirstName