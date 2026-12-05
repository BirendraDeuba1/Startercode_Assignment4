"""Automated acceptance tests for the Movie Ticket Booking System.

Each test is one Given/When/Then scenario from acceptance_scenarios.md.
The tests talk only to the Application Driver Layer (BookingDriver), never to
Movie, Customer or BookingSystem directly.
"""
import pytest

from drivers.booking_driver import BookingDriver


@pytest.fixture
def driver():
    """A fresh driver per scenario, so every test starts from a known state."""
    return BookingDriver()


# ---------- Successful scenarios ----------

def test_successful_booking_reduces_available_seats(driver):
    # Given a movie has 20 available seats
    driver.a_movie_with_seats(20)
    # And a customer is 25 years old
    driver.a_customer_aged(25)
    # When the customer books 2 tickets
    driver.customer_books(2)
    # Then the booking is successful
    assert driver.booking_succeeded()
    assert driver.booking_message() == "Booking successful"
    # And 18 seats remain available
    assert driver.seats_remaining() == 18


def test_customer_aged_exactly_13_can_book(driver):
    # Given a movie has 10 available seats
    driver.a_movie_with_seats(10)
    # And a customer is exactly 13 years old
    driver.a_customer_aged(13)
    # When the customer books 1 ticket
    driver.customer_books(1)
    # Then the booking is successful
    assert driver.booking_succeeded()
    # And 9 seats remain available
    assert driver.seats_remaining() == 9


def test_booking_the_last_seats_sells_the_movie_out(driver):
    # Given a movie has 5 available seats
    driver.a_movie_with_seats(5)
    # And a customer is 30 years old
    driver.a_customer_aged(30)
    # When the customer books 5 tickets
    driver.customer_books(5)
    # Then the booking is successful
    assert driver.booking_succeeded()
    # And 0 seats remain available
    assert driver.seats_remaining() == 0


# ---------- Failure scenarios ----------

def test_underage_customer_cannot_book(driver):
    # Given a movie has 20 available seats
    driver.a_movie_with_seats(20)
    # And a customer is 12 years old
    driver.a_customer_aged(12)
    # When the customer books 1 ticket
    driver.customer_books(1)
    # Then the booking is rejected for the age requirement
    assert not driver.booking_succeeded()
    assert driver.booking_message() == "Customer does not meet age requirement"
    # And 20 seats remain available
    assert driver.seats_remaining() == 20


@pytest.mark.parametrize("tickets", [0, -3])
def test_zero_or_negative_tickets_are_rejected(driver, tickets):
    # Given a movie has 20 available seats
    driver.a_movie_with_seats(20)
    # And a customer is 25 years old
    driver.a_customer_aged(25)
    # When the customer books 0 (or a negative number of) tickets
    driver.customer_books(tickets)
    # Then the booking is rejected as an invalid quantity
    assert not driver.booking_succeeded()
    assert driver.booking_message() == "Invalid ticket quantity"
    # And 20 seats remain available
    assert driver.seats_remaining() == 20


def test_cannot_book_more_tickets_than_available_seats(driver):
    # Given a movie has 3 available seats
    driver.a_movie_with_seats(3)
    # And a customer is 25 years old
    driver.a_customer_aged(25)
    # When the customer books 5 tickets
    driver.customer_books(5)
    # Then the booking is rejected for lack of seats
    assert not driver.booking_succeeded()
    assert driver.booking_message() == "Not enough seats available"
    # And 3 seats remain available
    assert driver.seats_remaining() == 3


def test_sold_out_movie_rejects_booking(driver):
    # Given a movie has 0 available seats
    driver.a_movie_with_seats(0)
    # And a customer is 25 years old
    driver.a_customer_aged(25)
    # When the customer books 1 ticket
    driver.customer_books(1)
    # Then the booking is rejected because the movie is sold out
    assert not driver.booking_succeeded()
    assert driver.booking_message() == "Movie sold out"
    # And 0 seats remain available
    assert driver.seats_remaining() == 0


def test_movie_sold_out_by_earlier_booking_rejects_next_customer(driver):
    # Given a movie has 2 available seats
    driver.a_movie_with_seats(2)
    # And a first customer books both seats
    driver.a_customer_aged(40)
    driver.customer_books(2)
    # And a second customer is 20 years old
    driver.a_customer_aged(20)
    # When the second customer books 1 ticket
    driver.customer_books(1)
    # Then the booking is rejected because the movie is sold out
    assert not driver.booking_succeeded()
    assert driver.booking_message() == "Movie sold out"
