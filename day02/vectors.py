import math

a0 = float(input("Enter 'a0' value: "))
a1 = float(input("Enter 'a1' value: "))
b0 = float(input("Enter 'b0' value: "))
b1 = float(input("Enter 'b1' value: "))
k = float(input("Enter 'k' value: "))

def add(a,b):
    return [a[0] + b[0], a[1] + b[1]]

def scale(a,k):
    return [a[0] * k, a[1] * k]

def dot(a,b):
    return a[0] * b[0] + a[1] * b[1]

def magnitude(a):
    return math.sqrt(a[0]**2 + a[1]**2)

def norm(a):
    return math.sqrt(dot(a,a))

print("Addition of vectors:", add([a0, a1], [b0, b1]))
print("Scaling vector a by k:", scale([a0, a1], k))
print("Dot product of vectors:", dot([a0, a1], [b0, b1]))
print("Magnitude of vector a:", magnitude([a0, a1]))
print("Norm of vector a:", norm([a0, a1]))