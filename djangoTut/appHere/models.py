from django.db import models
from django.utils import timezone

# Create your models here.
class appHereVariety(models.Model):
    APPHERE_TYPE_CHOICE=[
        ('01','TECH1'),
        ('02','TECH2'),
        ('03','TECH3'),
        ('04','TECH4'),
        ('05','TECH5'),
    ]
    name=models.CharField(max_length=100)
    image=models.ImageField(upload_to='appHeres/')
    date_added=models.DateTimeField(default=timezone.now)
    type=models.CharField(max_length=2, choices=APPHERE_TYPE_CHOICE)
    description=models.TextField(default='')

    def __str__(self):
        return self.name
