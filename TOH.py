def tower_of_hanoi(n, source, target, auxiliary):
    if n == 1:
        print(f"Move disk 1 from {source} to {target}")
        return
    
    tower_of_hanoi(n-1, source, auxiliary, target)
    
    print(f"Move disk {n} from {source} to {target}")
    
    tower_of_hanoi(n-1, auxiliary, target, source)


while True:
    try:
        n = int(input("Enter the number of disks: "))
        if n <= 0:
            print("Number of disks must be positive. Try again.")
            continue
        print(f"Solution for {n} disks:")
        tower_of_hanoi(n, 'A', 'C', 'B')
        break
    except ValueError:
        print("Invalid input! Please enter an integer.")
