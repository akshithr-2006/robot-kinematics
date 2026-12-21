import math
radius = float(input("Enter the radius (in meters): "))
speed = float(input("Enter the speed (in RPM): "))
omega = (speed * 2 * math.pi) / 60
formula = omega * radius
print(f"The linear speed is {formula} m/s.")