from django.db import models

# Create your models here.

class BaseModel(models.Model):
    h1 = models.TextField(max_length=256, null=True, blank=True)
    content = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to="header/", null=True, blank=True)

    def __str__(self):
        return self.h1

    class Meta:
        abstract = True

class Header(BaseModel):
    pass

class AboutMe(BaseModel):
    h2 = models.TextField(max_length=256, null=True, blank=True)
    h1 = None

    def __str__(self):
        return self.h2

class Collaboration(BaseModel):
    h2 = models.TextField(max_length=256, null=True, blank=True)
    h1 = None

    def __str__(self):
        return self.h2

class Portfolio(models.Model):
    image = models.ImageField(upload_to="header/", null=True, blank=True)
    title = models.CharField(max_length=256)
    sub_title = models.CharField(max_length=256)

    def __str__(self):
        return self.title
    
