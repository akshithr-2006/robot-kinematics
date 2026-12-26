import math

degrees = int(input("Enter degrees: "))
def deg2rad(degrees):
    return degrees * math.pi / 180

print(deg2rad(degrees))