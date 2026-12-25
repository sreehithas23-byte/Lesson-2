import math

try:
    angle_degrees = float(input("Enter an angle in degrees: "))
except ValueError:
    print("Invalid input. Please enter a number.")
else:
    angle_radians = math.radians(angle_degrees)

    print("Sine:", math.sin(angle_radians))
    print("Cosine:", math.cos(angle_radians))

    if math.isclose(math.cos(angle_radians), 0.0, abs_tol=1e-12):
        print("Tangent: undefined")
    else:
        print("Tangent:", math.tan(angle_radians))