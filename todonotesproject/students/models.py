from django.db import models

class note(models.Model):
    title = models.CharField(max_length=500)
    message = models.TextField()