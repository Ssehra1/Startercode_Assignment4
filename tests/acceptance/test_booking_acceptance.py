import pytest
from tests.acceptance.driver import BookingDriver


@pytest.fixture
def app():
    return BookingDriver()


# ---------- SUCCESS SCENARIOS ----------

def test_adult_books_tickets_successfully(app):
    # Given a movie has 20 available seats
    app.given_a_movie_with_seats(20)
    # And a customer is 25 years old
    app.given_a_customer_aged(25)
    # When the customer books 2 tickets
    app.when_the_customer_books(2)
    # Then the booking is successful
    assert app.booking_was_successful()
    # And 18 seats remain available
    assert app.seats_available() == 18


def test_customer_exactly_13_can_book(app):                       # Rule 1 boundary
    # Given a movie has 10 available seats
    app.given_a_movie_with_seats(10)
    # And a customer is 13 years old
    app.given_a_customer_aged(13)
    # When the customer books 1 ticket
    app.when_the_customer_books(1)
    # Then the booking is successful
    assert app.booking_was_successful()
    # And 9 seats remain available
    assert app.seats_available() == 9


# ---------- FAILURE SCENARIOS ----------

def test_underage_customer_cannot_book(app):                      # Rule 1
    # Given a movie has 20 available seats
    app.given_a_movie_with_seats(20)
    # And a customer is 12 years old
    app.given_a_customer_aged(12)
    # When the customer books 2 tickets
    app.when_the_customer_books(2)
    # Then the booking is rejected
    assert app.booking_was_rejected()
    # And 20 seats remain available
    assert app.seats_available() == 20


def test_zero_tickets_is_rejected(app):                           # Rule 2
    # Given a movie has 20 available seats
    app.given_a_movie_with_seats(20)
    # And a customer is 25 years old
    app.given_a_customer_aged(25)
    # When the customer books 0 tickets
    app.when_the_customer_books(0)
    # Then the booking is rejected
    assert app.booking_was_rejected()
    # And 20 seats remain available
    assert app.seats_available() == 20


def test_cannot_book_more_than_available_seats(app):              # Rule 3
    # Given a movie has 5 available seats
    app.given_a_movie_with_seats(5)
    # And a customer is 30 years old
    app.given_a_customer_aged(30)
    # When the customer books 6 tickets
    app.when_the_customer_books(6)
    # Then the booking is rejected
    assert app.booking_was_rejected()
    # And 5 seats remain available
    assert app.seats_available() == 5


def test_sold_out_movie_rejects_booking(app):                     # Rule 5
    # Given a movie has 3 available seats
    app.given_a_movie_with_seats(3)
    # And the movie is sold out
    app.given_the_movie_is_sold_out()
    # And a customer is 25 years old
    app.given_a_customer_aged(25)
    # When the customer books 1 ticket
    app.when_the_customer_books(1)
    # Then the booking is rejected
    assert app.booking_was_rejected()
    # And 0 seats remain available
    assert app.seats_available() == 0