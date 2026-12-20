
import random
import threading
from datetime import datetime


class DuplicateSeatError(Exception):
    pass


class InvalidCancellationError(Exception):
    pass


class Movie:

    def __init__(self, movie_name, total_seats):
        self.movie_name = movie_name
        self.total_seats = total_seats
        self.__booked_seats = set()
        self.lock = threading.Lock()

    def book_seats(self, seats):

        with self.lock:

            if len(seats) != len(set(seats)):
                raise DuplicateSeatError("Duplicate seats requested")

            for seat in seats:
                if seat < 1 or seat > self.total_seats:
                    raise ValueError("Invalid seat number")

            for seat in seats:
                if seat in self.__booked_seats:
                    raise DuplicateSeatError("Seat already booked")

            self.__booked_seats.update(seats)

    def cancel_seats(self, seats):

        with self.lock:

            for seat in seats:
                if seat not in self.__booked_seats:
                    raise InvalidCancellationError(
                        "Seat was not booked"
                    )

            for seat in seats:
                self.__booked_seats.remove(seat)

    def available_seats(self):
        return self.total_seats - len(self.__booked_seats)


class Booking:

    def __init__(self, movie, customer_name, seats):

        self.movie = movie
        self.customer_name = customer_name
        self.seats = seats

        self.movie.book_seats(self.seats)

        self.booking_number = random.randint(1000, 9999)
        self.booking_date = datetime.now()
        self.cancelled = False

    def display_ticket(self):

        print("Customer:", self.customer_name)
        print("Movie:", self.movie.movie_name)
        print("Seats:", self.seats)
        print("Booking Number:", self.booking_number)
        print("Booking Date:", self.booking_date)

    def cancel_ticket(self):

        if self.cancelled:
            raise InvalidCancellationError(
                "Ticket already cancelled"
            )

        self.movie.cancel_seats(self.seats)
        self.cancelled = True


def book_ticket(movie, customer, seats, bookings):

    try:
        booking = Booking(movie, customer, seats)

        bookings.append(booking)

        booking.display_ticket()

    except (DuplicateSeatError, ValueError) as e:
        print("Booking failed:", e)
