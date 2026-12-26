'''clamp(value, low, high). Return low if the value is below low, high if above high, otherwise the value. 
   You will use it for joint limits.'''
   
value = float(input("Enter value: "))
low = float(input("Enter low limit: "))
high = float(input("Enter high limit: "))
   
def clamp(value, low, high):
    if value < low:
        return low
    elif value > high:
        return high
    else:
        return value
    
print(clamp(value, low, high))