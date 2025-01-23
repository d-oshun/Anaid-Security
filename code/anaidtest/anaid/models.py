from django.db import models

class Category(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name


class Data(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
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


class App(models.Model):
    id = models.AutoField(primary_key=True)
    app_id = models.BigIntegerField()
    name = models.CharField(max_length=100, default='')
    category = models.ForeignKey('Category', on_delete=models.CASCADE)
    data = models.ManyToManyField('Data', related_name='apps')
    def __str__(self):
        return self.name
