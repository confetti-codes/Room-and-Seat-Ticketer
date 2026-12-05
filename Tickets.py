from Settings import Settings
class Tickets(Settings):
    def __init__(self, facilityName, password, rooms, rows, seats):
            super().__init__(facilityName, password, rooms, rows, seats)
            self.tickets = []

    @classmethod
    def load(cls, facilityName):
        instance = super().load(facilityName)
        instance.tickets = []
        return instance

    def isSeatTaken(self, room, row, seat):
        for ticket in self.tickets:
            if (ticket["room"] == room and
                ticket["row"] == row and
                ticket["seat"] == seat):
                return True
        return False

    def addTicket(self, codeName, room, row, seat, timestamp):
        if self.get("rooms") is None or self.get("rows") is None or self.get("seats") is None:
                return False
        if room > self.get("rooms") or row > self.get("rows") or seat > self.get("seats"):
                return False
        if room <= 0 or row <= 0 or seat <= 0:
                return False
        if self.isSeatTaken(room, row, seat):
                return False
        ticket = {
            "codeName": codeName,
            "room": room,
            "row": row,
            "seat": seat,
            "timestamp": timestamp
        }
        self.tickets.append(ticket)
        return True

    def removeTicket(self, codeName, room, row, seat):
        for ticket in self.tickets:
            if (
                ticket["codeName"] == codeName
                and ticket["room"] == room
                and ticket["row"] == row
                and ticket["seat"] == seat
            ):
                self.tickets.remove(ticket)
                return True
        return False

    def clearTickets(self):
        self.tickets.clear()
