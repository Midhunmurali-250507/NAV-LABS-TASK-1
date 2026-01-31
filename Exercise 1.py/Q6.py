print("1.Rectangle")
print("2.Circle")
choice=int(input("Enter choice(1 or 2):"))
if choice==1:
    length=float(input("Enter length:"))
    breadth=float(input("Enter breadth:"))
    area=length*breadth
    perimeter=2*(length+breadth)
    print("Area:",area)
    print("Perimeter:",perimeter)
elif choice==2:
    radius=float(input("Enter radius:"))
    area = 3.14159 * radius * radius
    circumference = 2 * 3.14159 * radius
    print("Area:", area)
    print("Circumference:", circumference)
else:
    print("Invalid choice")