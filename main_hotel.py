
import datetime
import threading
import hotelutils


# Q1, Q3, Q4, Q7 and Q9: Room class

class Room:

    def __init__(self, room_no, room_type, charge):
        self.room_no = room_no
        self.room_type = room_type
        self.__charge = charge
        self.booking_date = None
        self.days = 0

    # Getter
    def get_charge(self):
        return self.__charge

    # Setter
    def set_charge(self, charge):
        if charge > 0:
            self.__charge = charge
        else:
            raise ValueError("Invalid room charge")

    # Calculate total bill
    def calculate_bill(self, days):
        return self.__charge * days

    # Operator overloading
    def __add__(self, other):
        return self.__charge + other.__charge


# Q5: Hotel container class

class Hotel:

    def __init__(self):
        self.reservations = []
        self.lock = threading.Lock()

    def reserve_room(self, room, days):

        try:
            # Q6: Exception handling
            if days <= 0:
                raise ValueError("Booking days must be greater than zero")

            # Q10: Thread safety
            with self.lock:

                # Check whether room is already booked
                for r in self.reservations:
                    if r.room_no == room.room_no:
                        raise ValueError("Room already booked")

                # Q7: Store booking date
                room.booking_date = datetime.datetime.now()
                room.days = days

                self.reservations.append(room)

                print("Room", room.room_no, "reserved successfully")

        except ValueError as e:
            print("Error:", e)

    def display_reservations(self):

        print("\n----- HOTEL RESERVATIONS -----")

        for room in self.reservations:

            print("Room Number:", room.room_no)
            print("Room Type:", room.room_type)
            print("Room Charge:", room.get_charge())
            print("Booking Days:", room.days)
            print("Booking Date:", room.booking_date)
            print("Total Bill:", room.calculate_bill(room.days))
            print("-----------------------------")


# Main program starts here

# Q8: Import and use module
hotelutils.welcome()

# Q1 and Q2: Create objects
r1 = Room(101, "Deluxe", 2000)
r2 = Room(102, "Suite", 4000)
r3 = Room(103, "Standard", 1500)

# Q3: Getter and Setter
print("\nOriginal Charge:", r1.get_charge())

r1.set_charge(2500)

print("Updated Charge:", r1.get_charge())

# Q9: Operator overloading
print("\nCombined Room Charges:", r1 + r2)

# Q5: Create Hotel object
h1 = Hotel()

# Q10: Create multiple threads
t1 = threading.Thread(target=h1.reserve_room, args=(r1, 2))
t2 = threading.Thread(target=h1.reserve_room, args=(r2, 3))
t3 = threading.Thread(target=h1.reserve_room, args=(r3, 4))

# Start threads
t1.start()
t2.start()
t3.start()

# Wait for all threads
t1.join()
t2.join()
t3.join()

# Display all reservations
h1.display_reservations()

# Q8: Use utility module
bill = r1.calculate_bill(r1.days)
discount = hotelutils.calculate_discount(bill)

print("\nDiscount:", discount)
print("Final Bill:", bill - discount)
