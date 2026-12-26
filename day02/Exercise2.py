''' is_reachable(x, y, reach). Return True if the point (x, y) is no farther than reach from the origin (the robot base).'''

import math

x = float(input("Enter x value: "))
y = float(input("Enter y value: "))
reach = float(input("Enter reach value: "))

def is_reachable(x, y, reach):
    distance = math.sqrt(x**2 + y**2)
    if distance <= reach:
        return True
    else:
        return False
    
if is_reachable(x, y, reach):
    print("The point is reachable.")
else:
    print("The point is not reachable.")
    
