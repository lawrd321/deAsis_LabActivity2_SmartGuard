from django.db import models

class Building(models.Model):
    BUILDING_TYPES = [
        ('residential', 'Residential'),
        ('commercial', 'Commercial'),
        ('school', 'School'),
    ]
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    building_type = models.CharField(max_length=20, choices=BUILDING_TYPES)
    floors = models.IntegerField(default=1)

    def __str__(self):
        return self.name


class Sensor(models.Model):
    building = models.ForeignKey(Building, on_delete=models.CASCADE, related_name='sensors')
    sensor_id = models.CharField(max_length=50, unique=True)
    location_in_building = models.CharField(max_length=100)
    installed_date = models.DateField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.sensor_id


class EnergyReading(models.Model):
    sensor = models.ForeignKey(Sensor, on_delete=models.CASCADE, related_name='readings')
    timestamp = models.DateTimeField()
    voltage = models.FloatField()
    current = models.FloatField()
    power_usage = models.FloatField()
    power_factor = models.FloatField()

    def __str__(self):
        return f"{self.sensor} - {self.timestamp}"


class Anomaly(models.Model):
    ANOMALY_TYPES = [
        ('voltage_spike', 'Voltage Spike'),
        ('overload', 'Overload'),
        ('current_surge', 'Current Surge'),
        ('power_factor', 'Power Factor Issue'),
    ]
    SEVERITY_LEVELS = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]
    sensor = models.ForeignKey(Sensor, on_delete=models.CASCADE, related_name='anomalies')
    reading = models.ForeignKey(EnergyReading, on_delete=models.SET_NULL, null=True, blank=True)
    anomaly_type = models.CharField(max_length=30, choices=ANOMALY_TYPES)
    severity = models.CharField(max_length=10, choices=SEVERITY_LEVELS)
    detected_at = models.DateTimeField()
    resolved = models.BooleanField(default=False)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.anomaly_type} - {self.sensor}"