from django.db import models
class moviedb(models.Model):
    moviename = models.CharField(max_length=100)
    release_year = models.PositiveBigIntegerField(max_length=50)