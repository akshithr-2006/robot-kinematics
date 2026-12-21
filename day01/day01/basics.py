#BASICS
print("Basics")
robot_name = "ArmBot"  #String
joint_count = 6 #Integer
reach = 0.45 #Float

print(robot_name)
print("Joints:", joint_count)
print(f"{robot_name} has {joint_count} joints and can reach {reach} m.")
print(type(reach))
print()
#ARITHMETIC
print("Arithmetic")
print(7 + 2) #Addition
print(7 - 2) #Subtraction
print(7 * 2) #Multiplication
print(7 / 2) #Division
print(7 // 2) #Floor Division
print(7 % 2) #Modulus
print(7 ** 2) #Exponentiation
print(7 + 2 * 3) #Order of Operations
print((2 + 3) * 4) # 20, brackets first
print()
#MATH FUNCTIONS
print("Math Functions")
import math
print(math.pi) #Pi
print(math.sqrt(16)) #Square Root
print(math.sin(math.pi/2)) #Sine
print()
#INPUT AND CONVERSION
print("Input and Conversion")
text = input("Enter an angle in degrees: ")
angle = float(text) #Convert to float
print(f"You entered {angle} degrees.")
radians = math.radians(angle) #Convert to radians
print(f"{angle} degrees is {radians} radians.")