SERVICE_CHARGE = 50

def calculate_bill(units):
    charge, remaining = 0, units

    in_slab = min(remaining, 20)
    charge = charge + in_slab * 5
    remaining = remaining - in_slab

    in_slab = min(remaining, 30)
    charge = charge + in_slab * 7
    remaining = remaining - in_slab

    in_slab = min(remaining, 50)
    charge = charge + in_slab * 10
    remaining = remaining - in_slab

    charge = charge + remaining * 13
    return charge

while True:
    units = int(input("Enter units consumed (0 to quit): "))
    if units == 0:
        break
    if units < 0:
        print("Please enter valid units consumed!")
        continue

    energy_charge = calculate_bill(units)
    print("Total units consumed:", units)
    print("Energy charge: Rs", energy_charge)
    print("Service charge: Rs", SERVICE_CHARGE)
    print("Total: Rs", energy_charge + SERVICE_CHARGE)
    print()