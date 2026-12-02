# Accra Premiere Cinema & Lounge- Ticket Price Calculator
print("Welcome to Accra Premiere Cinema & Lounge!")

# Get user details
age = int(input("Enter your age: "))
show_hour = int(input("Enter showtime hour in 24-hour format(0 to 23):"))
tickets = int(input("How many tickets do you want? "))

# Check if input is valid before calculating
if age < 0 or age > 100 or show_hour < 0 or show_hour > 23 or tickets <= 0:
    print("Invalid input! Please check your age, show_hour, or number of tickets.")
else:
     # Decide ticket price based on age
    if age < 12:
        price = 40.0
        ticket_type = "Child"
    elif age >= 60:
        price = 50.0
        ticket_type = "Senior"
    else:
        price = 80.0
        ticket_type = "Adult"

 # Calculating cost before applying any discounts
    total = price * tickets

 # Give a 15% discount for afternoon shows (before 4 PM) or group bookings (4+ tickets)
    if show_hour < 16 or tickets >= 4:
        discount = total * 0.15
        total = total - discount
        print()
        print("Promo applied: 15% Afternoon / Group Discount!")
    else:
        discount = 0.0

 # Print final summary
    print()
    print("--- Booking Summary ---")
    print("Ticket Type: ", ticket_type)
    print("Number of Tickets: ", tickets)
    print("Discount Saved:  GHS",round(discount, 2))
    print("Final Total:  GHS", round(total,2))
