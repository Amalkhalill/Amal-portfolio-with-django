from django.db import models

# Create your models here.
class settings(models.Model):
    site_title=models.CharField(max_length=255)
    site_logo=models.CharField(max_length=255)
    phone=models.CharField(max_length=255)
    email=models.EmailField(max_length=255)
    cover_title=models.CharField(max_length=255)
    cover_desc=models.TextField()
    about_title=models.CharField(max_length=255)
    about_desc=models.TextField() 
    facebook=models.CharField(max_length=255)
    instagram=models.CharField(max_length=255)
    linkedin=models.CharField(max_length=255)
    github=models.CharField(max_length=255)
    
class services(models.Model):
    icon=models.CharField(max_length=200)
    title=models.CharField(max_length=255)
    desc=models.TextField()
    
class Customer(models.Model):
    c_title = models.CharField(max_length=255)
    c_desc = models.TextField()
    quote_icon = models.CharField(max_length=255)
    testi_desc = models.TextField()
    testi_name = models.CharField(max_length=255)
    testi_info = models.CharField(max_length=255)

    
    
    
    