"""Application Driver Layer for the acceptance tests.

The acceptance tests speak only in business terms (a movie with N seats, a
customer of age A, book T tickets). This driver translates those calls into
the Movie, Customer and BookingSystem API. If the API changes, only this file
changes; the scenarios stay the same.
"""
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


class BookingDriver:
    """Drives the booking system on behalf of the acceptance tests."""

    def __init__(self):
        self.system = BookingSystem()
        self.movie = None
        self.customer = None
        self.result = None

    # ----- Given -----
    def a_movie_with_seats(self, seats, title="The Batman"):
        """Given a movie has <seats> available seats."""
        self.movie = Movie(title, seats)

    def a_customer_aged(self, age, name="Customer"):
        """Given a customer is <age> years old."""
        self.customer = Customer(name, age)

    # ----- When -----
    def customer_books(self, tickets):
        """When the current customer books <tickets> tickets."""
        self.result = self.system.book_ticket(self.customer, self.movie, tickets)
        return self.result

    # ----- Then -----
    def booking_succeeded(self):
        """True if the last booking was accepted."""
        return self.result["success"]

    def booking_message(self):
        """The message shown to the customer for the last booking."""
        return self.result["message"]

    def seats_remaining(self):
        """How many seats are still available for the movie."""
        return self.movie.available_seats
