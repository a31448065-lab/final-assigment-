from ticket import Ticket

class Attendee:
    def __init__(self, email, name):
        self.email = email
        self.name = name
        self.ticket = None           # composition: Attendee owns a Ticket
        self.reservations = []       # association with Workshops

    def create_ticket(self, ticket):
        self.ticket = ticket         # composition: replace existing ticket if any

    def update_name(self, new_name):
        self.name = new_name

    def add_reservation(self, workshop):
        self.reservations.append(workshop)

    def remove_reservation(self, workshop):
        try:
            self.reservations.remove(workshop)
        except ValueError:
            pass

    def show_details(self):
        return f"Email: {self.email}, Name: {self.name}"
