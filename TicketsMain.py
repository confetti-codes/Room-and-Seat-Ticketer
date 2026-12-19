from datetime import datetime
from Tickets import Tickets

class TicketsMain(Tickets):

    def addTicketCommand(self, args):
        codeName, room, row, seat = args[1], int(args[2]), int(args[3]), int(args[4])
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        if self.get("rooms") is None or self.get("rows") is None or self.get("seats") is None:
            print("Error: Facility settings are not set.")
            return False
        if room > self.get("rooms") or row > self.get("rows") or seat > self.get("seats"):
            print("Error: Room, row, or seat number exceeds facility settings.")
            return False
        if room <= 0 or row <= 0 or seat <= 0:
            print("Error: Invalid room, row, or seat number.")
            return False
        if self.isSeatTaken(room, row, seat):
            print("Error: Seat is already taken.")
            return False
        
        self.addTicket(codeName, room, row, seat, timestamp)
        print(f"Ticket added for: {codeName}\nRoom: {room}\nRow: {row}\nSeat: {seat}\nTimestamp: {timestamp}")
        return True

    def autoTicketCommand(self, args):
        codeName = args[1]
        
        for room in range(1, self.get("rooms") + 1):
            for row in range(1, self.get("rows") + 1):
                for seat in range(1, self.get("seats") + 1):
                    if not self.isSeatTaken(room, row, seat):
                        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        if self.addTicket(codeName, room, row, seat, timestamp):
                            print(f"Ticket added for: {codeName}\nRoom: {room}\nRow: {row}\nSeat: {seat}\nTimestamp: {timestamp}")
                            return True
        print("Error: Could not add ticket. All seats are taken.")
        return False

    def removeTicketCommand(self, args):
        codeName, room, row, seat = args[1], int(args[2]), int(args[3]), int(args[4])
        if self.removeTicket(codeName, room, row, seat):
            print(f"Ticket removed for: {codeName}\nRoom: {room}\nRow: {row}\nSeat: {seat}")
            return True
        
        print("Error: Could not remove ticket. Check if the ticket exists.")
        return False

    def clearAllTicketsCommand(self):
        print("Are you sure you want to clear all tickets? This action cannot be undone. (y/n)")
        answer = input().strip().lower()
        if answer != 'y':
            if answer != 'n':
                print("Invalid input. Please enter 'y' or 'n'.")
            print("Clear all tickets command cancelled.")
            return False
        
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
