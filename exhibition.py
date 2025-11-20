class Exhibition:
    def __init__(self, exhibition_id, name):
        self.exhibition_id = exhibition_id
        self.name = name
        self.workshops = []   # aggregation relationship

    def add_workshop(self, workshop):
        self.workshops.append(workshop)

    def remove_workshop(self, workshop):
        try:
            self.workshops.remove(workshop)
        except ValueError:
            pass
