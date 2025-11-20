class Workshop:
    """
    Workshop with capacity and list of attendees.
    Composition/aggregation: Workshop can be part of an Exhibition.
    """
    def __init__(self, name: str, time_str: str, capacity: int):
        self.name = name
        self.time = time_str
        self.capacity = capacity
        self.attendees: List['Attendee'] = []

    def add_attendee(self, attendee: 'Attendee') -> bool:
        if len(self.attendees) < self.capacity:
            self.attendees.append(attendee)
            return True
        return False

    def remove_attendee(self, attendee: 'Attendee') -> bool:
        if attendee in self.attendees:
            self.attendees.remove(attendee)
            return True
        return False