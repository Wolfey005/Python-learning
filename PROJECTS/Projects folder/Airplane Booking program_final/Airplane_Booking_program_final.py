# Python Final Projecy  
# Name: Jenny Wolf
# Date: Nov 29,2026
# Desciption:
#        This program demonstrtates the use of Dictinaries, functions, classes
#        The program allows users to book flights, hotels and car rentals
#        A discount is applied depending on the services that are booked
######__________________________________________________________________


# #      1st menue Welcome to the Travel Booking System 
# 1. Book a flight 
# 2. Book a hotel 
# 3. Book a car rental 
# 4. View booking details 
# 5. Exit 
# Please select an option (1-5): 

# ### second menue ppop up  DESTINATION / FLICGHT
# Where are you heading? 
# Las Vegas 
# Enter the price of your flight: 
# 200 
# Flight to Las Vegas booked for $200.0. 

#        ### popu p 2 HOGEL

# Please select an option (1-5): 
# 2 
# Enter the price of the hotel: 
# 150 
# Hotel booked for $150.0.

# ###          pop up 3  car rental ( no example)
# Enter the price of the car: 
# 150 
# Hotel booked for $150.0. 


# ## popup 4  View booking details
# Please select an option (1-5): 
# 4 
# Booking Summary: 
# Flight: $200.0 
# Hotel: $150.0 
# Car Rental: $0 
# Total price before discount: $350.0 
# Applied discount: 10.0% 
# Total price after discount: $315.00

# ### pop up 5 exit 
# Please select an option (1-5): 
# 5 
# Thank you for using the Travel Booking System! Goodbye. 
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
    print("\nWelcome to the Travel Booking System") 
    print("1. Book a flight")
    print("2. Book a hotel")
    print("3. Book a car rental") 
    print("4. View booking details")
    print("5. Exit")

#Book a flight 
def book_flight(booking):
    destination = input("Where are you heading? ")
    flight_price = float(input("Enter the price of your flight: "))

    #check for invlaid price
    if flight_price < 0:
        raise ValueError("Flight price must be grater than 0.")

    booking["destination"] = destination
    booking ["flight"] = flight_price

    print(f"Flight to {destination} booked for ${flight_price}.")

# book a hotel
def book_hotel(booking):

    hotel_price = float(input("Enter the price of the hotel: "))

    #check for invalid price
        #check for invlaid price
    if hotel_price < 0:
        raise ValueError("hotel price must be grater than 0.")
    booking["hotel"] = hotel_price

    print(f"Hotel booked for ${hotel_price}.")

# book a rental car 
def book_car(booking):

    car_price = float(input("Enter the price of the car: "))

    #check for invalid price
        #check for invlaid price
    if hotel_price < 0:
        raise ValueError("Car price must be grater than 0.")
    booking["car"] = car_price

    print(f"Hotel booked for ${car_price}.")

#Display bookng summary
def view_booking(booking):

    #calculate total cost
    total =(
        booking["flight"]
        + booking["hotel"]
        + booking["car'"]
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
         and booking["car"] > 0
         ):
        discount = 10
    # calculate discount amount
    discount_amount = total* (discount/100)

    #calculate final total
    final_total = total - disount_amount

    #diplay booking summary
    print("\n Booking Summary")
    print(f"Flight: ${booking['flight']}")
    print(f"Hotel: ${booking['hotel']}")
    print(f"Car Rental: ${booking['car']}")

    print(f"Total price before discount: ${total}")
    print(f"Applied discount: {discount}%") 
    print(f"Total price after discount: ${final_total:.2f}") 
    print()
# Please select an option (1-5): 
# 4 
# Booking Summary: 
# Flight: $200.0 
# Hotel: $150.0 
# Car Rental: $0 
# Total price before discount: $350.0 
# Applied discount: 10.0% 
# Total price after discount: $315.00














#main
display_menu()
# while loop options

#3 Menue display

#4. get choice

#5 option 1

#option 2

#option 3
#
#option 4

# option 5
