import pickle
from attendee import Attendee
from exhibition import Exhibition
from workshop import Workshop
from exhibition_pass import ExhibitionPass
from all_access_pass import AllAccessPass

class ConferenceSystem:
    def __init__(self):
        self.attendees = []
        self.exhibitions = []
        self.load_data()

    def load_data(self):
        try:
            with open("attendees.pkl", "rb") as f:
                self.attendees = pickle.load(f)
        except (FileNotFoundError, EOFError):
            self.attendees = []

        try:
            with open("exhibitions.pkl", "rb") as f:
                self.exhibitions = pickle.load(f)
        except (FileNotFoundError, EOFError):
            self.setup_default_exhibitions()

    def save_data(self):
        with open("attendees.pkl", "wb") as f:
            pickle.dump(self.attendees, f)

        with open("exhibitions.pkl", "wb") as f:
            pickle.dump(self.exhibitions, f)

    def setup_default_exhibitions(self):
        e1 = Exhibition(1, "Climate Tech Innovations")
        e2 = Exhibition(2, "Sustainable Cities")
        e3 = Exhibition(3, "Community Action")

        w1 = Workshop("CT1", "AI for Climate", 30)
        w2 = Workshop("CT2", "Renewable Energy", 25)
        w3 = Workshop("SC1", "Smart Urban Planning", 20)
        w4 = Workshop("SC2", "Green Mobility", 25)
        w5 = Workshop("CA1", "Grassroots Leadership", 20)
        w6 = Workshop("CA2", "Community Resilience", 30)

        e1.add_workshop(w1)
        e1.add_workshop(w2)
        e2.add_workshop(w3)
        e2.add_workshop(w4)
        e3.add_workshop(w5)
        e3.add_workshop(w6)

        self.exhibitions = [e1, e2, e3]

    def register_attendee(self, email, name):
        a = Attendee(email, name)
        self.attendees.append(a)
        self.save_data()
        return a

    def find_attendee(self, email):
        for a in self.attendees:
            if a.email == email:
                return a
        return None

    def buy_exhibition_pass(self, attendee, exhibition_id):
        for e in self.exhibitions:
            if e.exhibition_id == exhibition_id:
                attendee.create_ticket(ExhibitionPass(exhibition_id))
                self.save_data()
                return True
        return False

    def buy_all_access_pass(self, attendee):
        attendee.create_ticket(AllAccessPass())
        self.save_data()
        return True

    def reserve_workshop(self, attendee, workshop_id):
        if attendee.ticket is None:
            return "No ticket"

        allowed_ids = attendee.ticket.get_access_scope()

        for ex in self.exhibitions:
            if ex.exhibition_id in allowed_ids:
                for w in ex.workshops:
                    if w.workshop_id == workshop_id:
                        if w.reserve_seat():
                            attendee.add_reservation(w)
                            self.save_data()
                            return "Reserved"
                        else:
                            return "Full"
        return "Not allowed"

    def get_daily_sales(self):
        # simple count of attendees with tickets
        count = 0
        for a in self.attendees:
            if a.ticket is not None:
                count += 1
        return count

    def upgrade_ticket(self, attendee, new_exhibition_id):
        if attendee.ticket is None:
            return "No ticket"

        if isinstance(attendee.ticket, AllAccessPass):
            return "Already All Access"

        attendee.create_ticket(ExhibitionPass(new_exhibition_id))
        self.save_data()
        return "Upgraded"
