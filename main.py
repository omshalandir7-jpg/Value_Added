
from ticket import Movie, Booking, book_ticket
import threading

movie1 = Movie("Avengers", 5)

bookings = []

t1 = threading.Thread(
    target=book_ticket,
    args=(movie1, "Rahul", [1, 2], bookings)
)

t2 = threading.Thread(
    target=book_ticket,
    args=(movie1, "Priya", [2, 3], bookings)
)

t3 = threading.Thread(
    target=book_ticket,
    args=(movie1, "Amit", [3, 4], bookings)
)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print("Available seats:", movie1.available_seats())

if bookings:
    bookings[0].cancel_ticket()
    