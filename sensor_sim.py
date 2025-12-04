sensor_values = [23, 25, 24, 26, 27, 25, 24, 23, 22, 24]

total = sum(sensor_values)
average = total / len(sensor_values)

for i, val in enumerate(sensor_values, 1):
    print(f"Sensor reading {i}: {val}")

print(f"Average sensor value: {average:.2f}")
