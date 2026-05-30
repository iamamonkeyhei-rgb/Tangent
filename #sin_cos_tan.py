#sin_cos_tan

import math

try:
    n = float(input("Enter the number you want to operate on"))
    c = int(input("Type 1 for sine, 2 for cosine, and 3 for tangent"))
    r = float(0)

    if c == 1:
        r = math.sin(n)
        print("Sine is",r)
    elif c == 2:
        r = math.csin(n)
        print("Cosine is",r)
    elif c == 3:
        r = math.sin(n)
        print("Tangent is",r)
    else:
        print("Type 1, 2, or 3")
    
except ValueError:
    print("Please give correct input")