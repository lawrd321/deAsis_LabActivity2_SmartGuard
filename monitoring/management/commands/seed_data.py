import random
from datetime import datetime, timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone
from monitoring.models import Building, Sensor, EnergyReading, Anomaly

class Command(BaseCommand):
    help = 'Seed the database with sample SmartGuard data'

    def handle(self, *args, **kwargs):
        # Clear old data
        Anomaly.objects.all().delete()
        EnergyReading.objects.all().delete()
        Sensor.objects.all().delete()
        Building.objects.all().delete()

        # Create 3 Buildings
        buildings_data = [
            ('Greenfield Residences', 'Brgy. Carmen, CDO', 'residential', 4),
            ('Bayview Commercial Center', 'Limketkai Area, CDO', 'commercial', 6),
            ('Sunrise Elementary School', 'Brgy. Nazareth, CDO', 'school', 2),
        ]
        buildings = []
        for name, loc, btype, floors in buildings_data:
            b = Building.objects.create(name=name, location=loc, building_type=btype, floors=floors)
            buildings.append(b)
        self.stdout.write(f'Created {len(buildings)} buildings')

        # Create 3 Sensors per Building (9 total)
        sensors = []
        for i, building in enumerate(buildings, 1):
            for j in range(1, 4):
                s = Sensor.objects.create(
                    building=building,
                    sensor_id=f'Sensor-{i}-{j}',
                    location_in_building=f'Floor {j}',
                    installed_date='2024-01-15',
                    is_active=True
                )
                sensors.append(s)
        self.stdout.write(f'Created {len(sensors)} sensors')

        # Create 120 EnergyReadings per Sensor (1080 total)
        all_readings = []
        base_time = timezone.now() - timedelta(days=5)
        for sensor in sensors:
            for k in range(120):
                ts = base_time + timedelta(hours=k)
                reading = EnergyReading.objects.create(
                    sensor=sensor,
                    timestamp=ts,
                    voltage=round(random.uniform(210, 240), 2),
                    current=round(random.uniform(5, 20), 2),
                    power_usage=round(random.uniform(1000, 5000), 2),
                    power_factor=round(random.uniform(0.75, 0.99), 3),
                )
                all_readings.append(reading)
        self.stdout.write(f'Created {len(all_readings)} energy readings')

        # Create 5 Anomalies per Sensor (45 total)
        anomaly_types = ['voltage_spike', 'overload', 'current_surge', 'power_factor']
        severities = ['low', 'medium', 'high']
        anomaly_count = 0
        for sensor in sensors:
            sensor_readings = list(EnergyReading.objects.filter(sensor=sensor))
            for _ in range(5):
                Anomaly.objects.create(
                    sensor=sensor,
                    reading=random.choice(sensor_readings),
                    anomaly_type=random.choice(anomaly_types),
                    severity=random.choice(severities),
                    detected_at=timezone.now() - timedelta(hours=random.randint(1, 100)),
                    resolved=random.choice([True, False]),
                    description='Auto-detected anomaly from seed data'
                )
                anomaly_count += 1
        self.stdout.write(f'Created {anomaly_count} anomalies')
        self.stdout.write(self.style.SUCCESS('✅ Database seeded successfully!'))