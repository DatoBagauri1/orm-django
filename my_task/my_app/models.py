from django.db import models

class Manufacturer(models.Model):
    manu_name = models.CharField(max_length=167)

    def __str__(self):
        return self.manu_name


class Car_Model(models.Model):
    model_name = models.CharField(max_length=167, unique=True)
    published = models.DateField()


    manu_f = models.ForeignKey(
        Manufacturer,
        on_delete=models.CASCADE,
    )

    def __str__(self):
        return self.model_name

class SerialNumber(models.Model):
    id_num = models.IntegerField(unique=True)

    model = models.OneToOneField(
        Car_Model,
        on_delete=models.CASCADE,
    )

    def __str__(self):
        return f'{self.model} -> {self.id_num}'






class Youtube_overview_videos(models.Model):
    url = models.URLField()
    description = models.TextField()


    CarM = models.ManyToManyField(Car_Model)

    def __str__(self):
        return self.url
