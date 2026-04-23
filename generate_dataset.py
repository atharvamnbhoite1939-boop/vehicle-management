"""Generate synthetic vehicle maintenance dataset for the ML model."""
import random
import csv

random.seed(42)

HEADERS = [
    "Mileage", "Reported_Issues", "Vehicle_Age",
    "Engine_Size", "Odometer_Reading",
    "Service_History", "Accident_History", "Need_Maintenance"
]

rows = []
for _ in range(1000):
    mileage = round(random.uniform(5, 25), 1)
    reported_issues = random.randint(0, 10)
    vehicle_age = random.randint(0, 20)
    engine_size = round(random.choice([1.0, 1.2, 1.5, 1.8, 2.0, 2.5, 3.0, 3.5, 4.0]), 1)
    odometer_reading = random.randint(1000, 200000)
    service_history = random.randint(0, 1)
    accident_history = random.randint(0, 1)

    # Rule-based labeling (logical: older, high issues, no service → needs maintenance)
    score = 0
    score += 1 if mileage < 10 else 0
    score += 1 if reported_issues >= 4 else 0
    score += 1 if vehicle_age >= 8 else 0
    score += 1 if odometer_reading >= 80000 else 0
    score += 1 if service_history == 0 else 0
    score += 1 if accident_history == 1 else 0

    need_maintenance = 1 if score >= 3 else 0
    # Add some noise
    if random.random() < 0.08:
        need_maintenance = 1 - need_maintenance

    rows.append([
        mileage, reported_issues, vehicle_age,
        engine_size, odometer_reading,
        service_history, accident_history, need_maintenance
    ])

with open("vehicle_maintenance_data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(HEADERS)
    writer.writerows(rows)

print(f"Generated {len(rows)} rows -> vehicle_maintenance_data.csv")
