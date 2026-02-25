i1 = input("Item 1 name:  ")
p1 = float(input("Item 1 price: "))
i2 = input("Item 2 name:  ")
p2 = float(input("Item 2 price: "))
i3 = input("Item 3 name:  ")
p3 = float(input("Item 3 price: "))
n = input("Are you a club member? (yes/no): ")
print("\n---------- Rental Bill ----------")
print(f'{i1}          {p1}')
print(f'{i2}          {p2}')
print(f'{i3}          {p3}')
ps = p1 + p2 + p3
a = ps > 80
cd = ps * 0.2 * a
ad = ps - cd
inf = ad * 0.09 * (n == "no")
nm = n == "no"
t = ad +inf
print("-"*33)
print(f'Subtotal                    ${ps:.2f}')
print(f'Club discount (20%)        -${cd:.2f}')
print(f'After discount              ${ad:.2f}')
print(f'Insurance fee (9%)          ${inf:.2f}')
print("-"*33)
print(f'Total                       ${t:.2f}')
print("-"*33)
print(f'Discount applied  : {a}')
print(f'Insurance applied : {nm}')
print("-"*33)