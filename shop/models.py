from django.db import models

# eski Category va Product klasslari

# ularning pastida Avtosalon va Transpor

class Avtosalon(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.name


class Transport(models.Model):
    avtosalon = models.ForeignKey(Avtosalon, on_delete=models.CASCADE, related_name='transports')
    name = models.CharField(max_length=100)
    color = models.CharField(max_length=50)
    year = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return self.name