TOTAL_SEATS = 350

sold_tickets = 0
total_bookings = 0
rejected_bookings = 0

while True:
    if sold_tickets == TOTAL_SEATS:
        break

    n = int(input("Enter number of tickets (0 to exit): "))

    if n == 0:
        break

    if n < 1 or n > 15:
        print("BOOKING REJECTED - Invalid ticket count")
        rejected_bookings += 1
        continue

    if sold_tickets + n > TOTAL_SEATS:
        print("BOOKING REJECTED - Not enough seats")
        rejected_bookings += 1
        continue

    valid_booking = True

    for i in range(n):
        age = int(input(f"Enter age for person {i+1}: "))

        if age < 12:
            valid_booking = False

    if not valid_booking:
        print("BOOKING REJECTED - Age restriction")
        rejected_bookings += 1
        continue

    sold_tickets += n
    total_bookings += 1

    print(f"BOOKING CONFIRMED - {n} tickets")

remaining = TOTAL_SEATS - sold_tickets

print("\nFINAL REPORT")
print("Total Bookings:", total_bookings)
print("Total Tickets Sold:", sold_tickets)
print("Rejected Bookings:", rejected_bookings)
print("Remaining Seats:", remaining)