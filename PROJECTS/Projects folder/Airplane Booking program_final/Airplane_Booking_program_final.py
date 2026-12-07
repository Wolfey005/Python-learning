# Python Final Project
# Name: Jenny Wolf
# Date: Nov 29,2026
# Desciption:
#        This program demonstrtates the use of Dictinaries, functions, and exceptions handling.
#        The program allows users to book flights, hotels and car rentals
#        A discount is applied depending on the services that are booked

##########################################################################################

#1. create dictionary 
booking = {
    "destination" : "",
    "flight" : 0.0,
    "hotel" : 0.0,
    "car": 0.0
}

# display menue options
def display_menu():
    print("Welcome to the Travel Booking System")
    print("1. Book a flight")
    print("2. Book a hotel")
    print("3. Book a car rental")
    print("4. View booking details")
    print("5. Exit")
    print()

#get a valid price from user 
def get_price(prompt):
    while True:
        try:
            price = float(input(prompt))

            if price <= 0:
                raise ValueError("\n\n***** Price must be greater than $0 *****\n***** Please enter another value *****\n")
            return price
        except ValueError as excpt:
            print(excpt)

#Book a flight 
def book_flight(booking):
    destination = input("Where are you heading?\n")
    flight_price = get_price("Enter the price of your flight:\n")

    booking["destination"] = destination
    booking ["flight"] = flight_price

    print(f"\nFlight to {destination} booked for ${flight_price}.\n\n")

# book a hotel
def book_hotel(booking):
    hotel_price = get_price("Enter the price of the hotel:\n")
    
    booking["hotel"] = hotel_price

    print(f"\nHotel booked for ${hotel_price}.\n\n")

# book a rental car 
def book_car(booking):

    car_price = get_price("Enter the price of the car rental:\n")
    
    booking["car"] = car_price
    print(f"\nCar rental booked for ${car_price}.\n\n")

#Display bookng summary
def view_booking(booking):
    #calculate total cost
    total =(
        booking["flight"]
        + booking["hotel"]
        + booking["car"]
        )
    #Determine discount percentatge
    discount = 0
    # 20% discount if all three are booked
    if ( booking["flight"] > 0 
       and booking["hotel"] > 0
       and booking ["car"] > 0
       ):
        discount = 20
    # 10% discount if flight and hotel are booked 
    elif ( booking["flight"] > 0
         and booking["hotel"] > 0
         ):
        discount = 10
    # calculate discount amount
    discount_amount = total * (discount/100)
    #calculate final total
    final_total = total - discount_amount
    print()

    #diplay booking summary
    print("\nBooking Summary:\n")
    print(f"Flight: ${booking['flight']}")
    print(f"Hotel: ${booking['hotel']}")
    if booking["car"] == 0:
        print("Car Rental: $0")
    else:
       print(f"Car Rental: ${booking['car']}")
    print(f"Total price before discount: ${total}")
    print(f"Applied discount: {discount:.1f}%")
    print(f"Total price after discount: ${final_total:.2f}\n\n")

#main
while True:
    display_menu()

    try:
        choice = input("\nPlease select an option (1-5):\n")
        if choice == "1":
            book_flight(booking)
        elif choice == "2":
            book_hotel(booking)
        elif choice == "3":
            book_car(booking)
        elif choice == "4":
            view_booking(booking)
        elif choice == "5":
            print("Thank you for using the Travel Booking System! Goodbye.")
            break
        else : 
            raise ValueError("Invalid option. Please select a number between 1 and 5.")
    # converson errors and raised ValueErrors
    except ValueError as excpt:
        print(excpt)
