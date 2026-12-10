"""Application Driver: translates business intent into calls on the app."""
from movie_booking.movie import Movie             # ADAPT imports
from movie_booking.customer import Customer       # ADAPT imports
from movie_booking.booking_system import BookingSystem    # ADAPT imports


class BookingDriver:
    def __init__(self):
        self._system = BookingSystem()                    # ADAPT if it takes args
        self._movie = None
        self._customer = None
        self._succeeded = None
        self._error = None

    # ---- Given ----
    def given_a_movie_with_seats(self, seats: int):
        self._movie = Movie("Test Movie", seats)          # ADAPT constructor

    def given_a_customer_aged(self, age: int):
        self._customer = Customer("Test Customer", age)   # ADAPT constructor

    def given_the_movie_is_sold_out(self):
        # Sell every seat using a valid adult so the state is real, not faked
        adult = Customer("Seat Filler", 30)               # ADAPT
        self._system.book_tickets(adult, self._movie, self.seats_available())  # ADAPT

    # ---- When ----
    def when_the_customer_books(self, quantity: int):
        try:
            result = self._system.book_tickets(           # ADAPT method name/args
                self._customer, self._movie, quantity
            )
            # ADAPT: if your method returns True/False, use it; if it returns
            # nothing and raises on failure, treat no exception as success.
            self._succeeded = True if result is None else bool(result)
            self._error = None
        except Exception as exc:                          # ADAPT to your exception types
            self._succeeded = False
            self._error = exc

    # ---- Then ----
    def booking_was_successful(self) -> bool:
        return self._succeeded is True

    def booking_was_rejected(self) -> bool:
        return self._succeeded is False

    def seats_available(self) -> int:
        return self._movie.available_seats     