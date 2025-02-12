from django.db import models

class Category(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    risk_score = models.FloatField(default=0.0)
    def __str__(self):
        return self.name


class Data(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, unique=True) 
    SENSITIVITY_CHOICES = [
        ('high', 'High'),
        ('medium', 'Medium'),
        ('low', 'Low'),
    ]
    sensitivity = models.CharField(
        max_length=10,
        choices=SENSITIVITY_CHOICES,
        default='medium',
    )
    def __str__(self):
        return self.name


class APP(models.Model):
    id = models.AutoField(primary_key=True)
    APP_id = models.BigIntegerField(unique=True)
    name = models.CharField(max_length=100, default='',)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    data = models.ManyToManyField(Data, related_name='APPs')
    risk_score = models.FloatField(default=0.0)
    rel_risk_score = models.FloatField(default=0.0)
    def __str__(self):
        return self.name
