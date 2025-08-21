from django.db import models


class Avtosalon(models.Model):
    title=models.CharField(max_length=30)
    adress=models.CharField(max_length=25)
    email=models.CharField(max_length=20)
    phone_numbers=models.CharField(max_length=12)
    def __str__(self):
        return self.title

class Category(models.Model):
    brand=models.CharField(max_length=15)
    model=models.CharField(max_length=15)
    year=models.IntegerField()
    price=models.CharField(max_length=15)
    def __str__(self):
        return f"{self.brand} {self.model}"

class info(models.Model):
    model=models.ForeignKey(Category,on_delete=models.CASCADE)
    accelaration=models.CharField(max_length=18)
    horse_power=models.CharField(max_length=15)
    petrol_type=models.CharField(max_length=15)
    fuel_consuption=models.CharField(max_length=15)

    def __str__(self):
        return f"{self.model.brand} {self.model.model} Info"
