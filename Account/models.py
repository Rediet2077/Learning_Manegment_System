from django.db import models

class Loginmodel(models.Model):
    username = models.CharField(max_length=150)
    password = models.CharField(max_length=128) # Stores the hashed password

    def __str__(self):
        return self.username