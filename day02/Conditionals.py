battery = float(input("Enter battery percentage: "))

if battery < 10:
    print("Critical: Return to docking station immediately!")
elif battery < 25:
    print("Low: Finish task and charge soon.")
else:
    print("Battery Ok.")