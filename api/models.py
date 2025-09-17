from django.db import models

# Create your models here.
class BlogPost(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    published_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Product(models.Model):
    name = models.CharField(max_length=255)
    price = models.IntegerField()

    def __str__(self):
        return self.name
    

class Robot(models.Model):
    name = models.CharField(max_length=255)
    material = models.CharField(max_length=255)

    def __str__(self):
        return self.name
    
    
class Tool(models.Model):
    product = models.CharField(max_length=255)
    made = models.CharField(max_length=255)

    def __str__(self):
        return self.product