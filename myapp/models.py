from django.db import models

# Create your models here.

class formtbl(models.Model):
    id=models.AutoField(primary_key=True)
    Name=models.CharField(max_length=100)
    Father=models.CharField(max_length=100)
    Mobile=models.CharField(max_length=10)
    email=models.EmailField(max_length=20)
    Password=models.CharField(max_length=8)

    def __str__(self):
        return f"{self.id},{self.Name},{self.Father},{self.Mobile},{self.email},{self.Password}"

class filetbl(models.Model):
    id=models.AutoField(primary_key=True)
    filename=models.FileField()

    def __str__(self):
        return f"{self.id},{self.filename}"

class signuptbl(models.Model):
    id=models.AutoField(primary_key=True)
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    city=models.CharField(max_length=100)

    def __str__(self):
        return f"{self.id},{self.name},{self.email},{self.password},{self.city}"