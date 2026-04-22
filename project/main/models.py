from django.db import models
from datetime import  datetime

class Brand(models.Model):
    name=models.CharField(max_length=100, unique=True)
    def __str__(self):
        return self.name
    def __repr__(self):
        return f"Pk: {self.pk}. Name: {self.name}"
class Car(models.Model):
    name=models.CharField(max_length=150)
    text = models.TextField(blank=True, null=True)
    price=models.IntegerField()
    published_year = models.PositiveSmallIntegerField(default=datetime.now().year)
    views = models.IntegerField(default=0)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    image=models.ImageField(upload_to='images/', null=True, blank=True)
    def __str__(self):
        return self.name
    def __repr__(self):
        return f"Pk: {self.pk}. Name: {self.name}"



