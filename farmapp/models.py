from django.db import models

class Farm(models.Model):
    name = models.CharField(max_length=100)
    owner = models.CharField(max_length=100)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    def __str__(self):
        return f"{self.name} ({self.owner})"


class FieldBoundary(models.Model):
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE)
    area_name = models.CharField(max_length=100)
    boundary_description = models.TextField(blank=True)  # placeholder for polygon description

    def __str__(self):
        return f"{self.area_name} — {self.farm.name}"


class Crop(models.Model):
    CROP_CHOICES = [
        ('wheat', 'Wheat'),
        ('corn', 'Corn'),
        ('rice', 'Rice'),
    ]
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE)
    crop_type = models.CharField(max_length=10, choices=CROP_CHOICES)
    planted_area = models.FloatField(help_text="Area in hectares")

    def __str__(self):
        return f"{self.get_crop_type_display()} — {self.farm.name}"

