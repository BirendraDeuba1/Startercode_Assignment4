Feature: Movie Ticket Booking
  As a cinema customer
  I want to book tickets for a movie
  So that I have a seat for the show

  Business rules
  1. Customers must be at least 13 years old to book tickets.
  2. Ticket quantity must be greater than zero.
  3. Customers cannot book more tickets than available seats.
  4. Successful bookings reduce the available seat count.
  5. Sold-out movies cannot accept additional bookings.

  # ---------- Successful scenarios ----------

  Scenario: Successful booking reduces available seats            (Rule 4)
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books 2 tickets
    Then the booking is successful
    And 18 seats remain available

  Scenario: Customer aged exactly 13 can book                     (Rule 1, boundary)
    Given a movie has 10 available seats
    And a customer is 13 years old
    When the customer books 1 ticket
    Then the booking is successful
    And 9 seats remain available

  Scenario: Booking the last seats sells the movie out             (Rules 3 and 4, boundary)
    Given a movie has 5 available seats
    And a customer is 30 years old
    When the customer books 5 tickets
    Then the booking is successful
    And 0 seats remain available

  # ---------- Failure scenarios ----------

  Scenario: Underage customer cannot book                          (Rule 1)
    Given a movie has 20 available seats
    And a customer is 12 years old
    When the customer books 1 ticket
    Then the booking is rejected with "Customer does not meet age requirement"
    And 20 seats remain available

  Scenario Outline: Zero or negative tickets are rejected          (Rule 2)
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books <tickets> tickets
    Then the booking is rejected with "Invalid ticket quantity"
    And 20 seats remain available
    Examples:
      | tickets |
      | 0       |
      | -3      |

  Scenario: Cannot book more tickets than available seats          (Rule 3)
    Given a movie has 3 available seats
    And a customer is 25 years old
    When the customer books 5 tickets
    Then the booking is rejected with "Not enough seats available"
    And 3 seats remain available

  Scenario: Sold-out movie rejects a booking                       (Rule 5)
    Given a movie has 0 available seats
    And a customer is 25 years old
    When the customer books 1 ticket
    Then the booking is rejected with "Movie sold out"
    And 0 seats remain available

  Scenario: Movie sold out by an earlier booking rejects the next customer   (Rules 4 and 5)
    Given a movie has 2 available seats
    And a first customer books 2 tickets
    And a second customer is 20 years old
    When the second customer books 1 ticket
    Then the booking is rejected with "Movie sold out"
