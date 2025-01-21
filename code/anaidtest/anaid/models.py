from django.db import models

class App(models.Model):
    id = models.AutoField(primary_key=True)
    app_id = models.IntegerField()
    app_name = models.CharField(max_length=100, default='')
    data = models.ManyToManyField('Data', related_name='apps')
    def __str__(self):
        return self.app_name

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