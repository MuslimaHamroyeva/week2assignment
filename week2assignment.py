i1 = input("Item 1 name:  ")
p1 = float(input("Item 1 price: "))
i2 = input("Item 2 name:  ")
p2 = float(input("Item 2 price: "))
i3 = input("Item 3 name:  ")
p3 = float(input("Item 3 price: "))
n = input("Are you a club member? (yes/no): ")
ren = " Rental Bill "
print(f"\n{ren:-^34}")
print(f'{i1:20} {f"${p1:.2f}":>12}')
print(f'{i2:20} {f"${p2:.2f}":>12}')
print(f'{i3:20} {f"${p3:.2f}":>12}')
ps = p1 + p2 + p3
a = ps > 80
cd = ps * 0.2 * a
ad = ps - cd
inf = ad * 0.09 * (n == "no")
nm = n == "no"
t = ad +inf
print("-" * 33)
print(f'{"Subtotal":<20} {f"${ps:.2f}":>12}')
if cd > 0:
    print(f'{"Club discount (20%)":<20}{f"-${cd:.2f}":>12}')
else:
    print(f'{"Club discount (20%)":<20}{f"${cd:.2f}":>12}')
print(f'{"After discount":<20} {f"${ad:.2f}":>12}')

if inf > 0:
    print(f'{"Insurance fee (9%)":<20}{f"+${inf:.2f}":>12}')
else:
    print(f'{"Insurance fee (9%)":<20} {f"${inf:.2f}":>12}')
    
print("-" * 33)
print(f'{"Total":<20} {f"${t:.2f}":>12}')
print("-" * 33)
print(f'Discount applied  : {a}')
print(f'Insurance applied : {nm}')
print("-" * 33)