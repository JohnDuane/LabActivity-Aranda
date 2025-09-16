def gcd(a, b):
    
    if b == 0:
        return a
    else:
        return gcd(b, a % b)

def lcm(a, b):
    return abs(a * b) // gcd(a, b)


while True:
    try:
        x = int(input("Enter a value for x: "))
        y = int(input("Enter a value for y: "))

        if x <= 0 or y <= 0:
            print("Values must be positive and non-zero. Try again.")
            continue

        print(f"The LCM of {x} and {y} is = {lcm(x, y)}")
        break
    except ValueError:
        print("Invalid input! Please enter integers only.")
