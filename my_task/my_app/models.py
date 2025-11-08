from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=167)              
    pages = models.IntegerField()                         
    published = models.DateField()                         

    def get_field_value(self):
        return str(self.title)


class Movie(models.Model):
    rating = models.FloatField()                          
    duration = models.DurationField()                      
    release_year = models.SmallIntegerField()             

    def get_field_value(self):
        return str(self.rating)


class Website(models.Model):
    url = models.URLField()                               
    is_active = models.BooleanField()                      
    description = models.TextField()                      

    def get_field_value(self):
        return str(self.url)
