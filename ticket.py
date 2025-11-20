class Ticket:
    def __init__(self, ticket_id, ticket_type, price):
        self.ticket_id = ticket_id
        self.ticket_type = ticket_type
        self.price = price
        self.workshops = []
        self.reservations = []

    def remove_workshop(self, workshop):
        try:
            self.workshops.remove(workshop)
        except ValueError:
            pass

    def remove_reservation(self, reservation):
        try:
            self.reservations.remove(reservation)
        except ValueError:
            pass
