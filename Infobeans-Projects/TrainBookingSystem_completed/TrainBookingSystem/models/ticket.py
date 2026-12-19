class Ticket:
    """A confirmed booking.

    Supports dictionary-style access (ticket["pnr"]) so it works with the
    existing code that reads bookings like booking["pnr"], booking["train"].
    """

    def __init__(self, pnr, passengers, train, seats, total_fare,
                 status="CONFIRMED"):
        self.pnr = pnr
        self.passengers = passengers
        self.train = train
        self.seats = seats
        self.total_fare = total_fare
        self.status = status

    def __getitem__(self, key):
        try:
            return getattr(self, key)
        except AttributeError:
            raise KeyError(key)
