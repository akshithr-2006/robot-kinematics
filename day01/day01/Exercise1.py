import math
# DEGREES TO RADIANS
angle = float(input("Enter angle in degrees: ")) 
radians = angle * (math.pi/180)
print(f"{angle} degrees is equal to {radians} radians.")

# RADIANS TO DEGREES
radians_input = float(input("Enter your angles in radians: "))
degrees = radians_input * (180/math.pi)
print(f"{radians_input} radians is equal to {degrees} degrees.")
