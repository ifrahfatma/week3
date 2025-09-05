print("Kia Ora, this is a parking meter")

ParkTime = 4  # hours
rate_first_3 = 4
rate_after_3 = 2

if ParkTime <= 3:
    cost = ParkTime * rate_first_3
else:
    cost = (3 * rate_first_3) + ((ParkTime - 3) * rate_after_3)

print("Total parking cost for", ParkTime, "hours is: $", cost)
