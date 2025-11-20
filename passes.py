from ticket import Ticket

class ExhibitionPass(Ticket):
    def __init__(self, ticket_id, price):
        super().__init__(ticket_id, "Exhibition", price)


class AllAccessPass(Ticket):
    def __init__(self, ticket_id, price):
        super().__init__(ticket_id, "All Access", price)
