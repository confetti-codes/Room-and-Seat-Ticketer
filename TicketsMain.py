from datetime import datetime
from Tickets import Tickets

class TicketsMain(Tickets):

    def addTicketCommand(self, args):
        codeName, room, row, seat = args[1], int(args[2]), int(args[3]), int(args[4])
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        if self.addTicket(codeName, room, row, seat, timestamp):
            print(f"Ticket added: {codeName} - Room: {room}, Row: {row}, Seat: {seat}, Timestamp: {timestamp}")
            return True
        print("Error: Could not add ticket. Check if the seat is already taken or if the room, row, and seat numbers are valid.")
        return False

    def autoTicketCommand(self, args):
        codeName = args[1]
        if len(args) > 2:
            print("Error: Auto ticket command does not take additional arguments.")
            return False
        for room in range(1, self.get("rooms") + 1):
            for row in range(1, self.get("rows") + 1):
                for seat in range(1, self.get("seats") + 1):
                    if not self.isSeatTaken(room, row, seat):
                        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        if self.addTicket(codeName, room, row, seat, timestamp):
                            print(f"Ticket added: {codeName} - Room: {room}, Row: {row}, Seat: {seat}, Timestamp: {timestamp}")
                            return True
        print("Error: Could not add ticket. All seats are taken.")
        return False

    def removeTicketCommand(self, args):
        codeName, room, row, seat = args[1], int(args[2]), int(args[3]), int(args[4])
        if self.removeTicket(codeName, room, row, seat):
            print(f"Ticket removed: {codeName} - Room: {room}, Row: {row}, Seat: {seat}")
            return True
        print("Error: Could not remove ticket. Check if the ticket exists.")
        return False

    def clearAllTicketsCommand(self):
        if len(self.tickets) == 0:
            print("No tickets to clear.")
            return False
        self.clearTickets()
        print("All tickets cleared.")
        return True

    def listTicketsCommand(self):
        if len(self.tickets) == 0:
            print("No tickets found.")
            return False
        print("|Code Name|Room No.|Row No.|Seat No.| Timestamp |")
        for ticket in sorted(self.tickets, key=lambda t: t['timestamp']):
            print(f"|{ticket['codeName']}| {ticket['room']} | {ticket['row']} | {ticket['seat']} | {ticket['timestamp']} |")
        return True

    def listAvailableSeatsCommand(self):
        if self.get("rooms") is None or self.get("rows") is None or self.get("seats") is None:
            print("Error: Facility settings are not set.")
            return False
        print("|Room No.|Row No.|Seat No.|")
        for room in range(1, self.get("rooms") + 1):
            for row in range(1, self.get("rows") + 1):
                for seat in range(1, self.get("seats") + 1):
                    if not self.isSeatTaken(room, row, seat):
                        print(f"| {room} | {row} | {seat} |")
        return True
