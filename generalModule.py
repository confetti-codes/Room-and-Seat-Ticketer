from datetime import datetime
import random

numberOfRooms = None
numberOfRows = None
numberOfSeats = None
facilityName = None 

assigningState = ("manual", "auto", "random")

currentAssigningState = assigningState[0] #manual by default

tickets = []

#save deletions

def isSeatTaken(room, row, seat):
    for ticket in tickets:
        if (ticket["room"] == room and
            ticket["row"] == row and
            ticket["seat"] == seat):
            return True
    return False

def createTicket(name, room, row, seat):
    if numberOfRooms is None or numberOfRows is None or numberOfSeats is None or facilityName is None:
        print("Error: unassigned or invalid setting variables")
        return
    if room > numberOfRooms or row > numberOfRows or seat > numberOfSeats:
        print("Error: Invalid room, row, or seat number")
        return
    if room <= 0 or row <= 0 or seat <= 0:
        print("Error: Invalid room, row, or seat number")
        return
    if isSeatTaken(room, row, seat):
        print ("Error: seat already taken")
        return
    
    ticket = {
        "name": name,
        "room": room,
        "row": row,
        "seat": seat,
        "timestamp": datetime.now()
    }

    tickets.append(ticket)
    print(f"Ticket: {name}-{room}-{row}-{seat}[{ticket['timestamp'].strftime('%Y-%m-%d %I:%M %p')}]")

def deleteTicket(Lname, Lroom, Lrow, Lseat):
    for ticket in tickets:
        if ticket ["name"] == Lname and ticket["room"] == Lroom and ticket["row"] == Lrow and ticket["seat"] == Lseat:
            tickets.remove(ticket)
            print ("ticket deleted")
            return
        
    print ("Error: ticket does not exist")

def clearAll ():
    tickets.clear()
    
def displayAvailableSeats():
    if numberOfRooms is None or numberOfRows is None or numberOfSeats is None:
        print("Error: settings have not been set")
        return

    print(f"Available seats at {facilityName}:")
    found_seats = False

    for room in range(1, numberOfRooms + 1):
        available_rows = []

        for row in range(1, numberOfRows + 1):
            seats = [
                str(seat)
                for seat in range(1, numberOfSeats + 1)
                if not isSeatTaken(room, row, seat)
            ]
            if seats:
                available_rows.append((row, seats))

        if available_rows:
            found_seats = True
            print(f"\nRoom {room}:")
            for row, seats in available_rows:
                print(f"  Row {row}: {', '.join(seats)}")

    if not found_seats:
        print("No available seats")

def setSettings(LfacilityName, LnumberOfRooms, LnumberOfRows, LnumberOfSeats):
    global facilityName, numberOfRooms, numberOfRows, numberOfSeats
    facilityName = LfacilityName
    numberOfRooms = LnumberOfRooms
    numberOfRows = LnumberOfRows
    numberOfSeats = LnumberOfSeats    
    print(f"Settings set for {facilityName}: {numberOfRooms} rooms, {numberOfRows} rows, {numberOfSeats} seats")

def display ():
    try:
        print(f"{numberOfRooms} rooms, {numberOfRows} rows, {numberOfSeats} seats")
        print ("|Name|Room No.|Row No.|Seat No.| Timestamp |")
        for ticket in sorted(tickets, key = lambda t: t['timestamp']):
            print(f"|{ticket['name']}| {ticket['room']} | {ticket['row']} | {ticket['seat']} | {ticket['timestamp'].strftime('%Y-%m-%d %I:%M %p')} |")
    except:
        print("Error: Invalid Command")

def tryFunc (function, *args):
    try:
        function(*args)
    except Exception as e:
        print(f"Error: {e}")

def clearAllCommand ():
    while True:
        if len(tickets) == 0:
                print ("No Tickets found")
                break

        print("Warning: All tickets will be cleared")
        print("are you sure?(y/n)")
        answer = input().casefold()
        if answer == "y".casefold():
            count = len(tickets)
            clearAll()
            print(f"{count} tickets cleared")
            break
        elif answer == "n".casefold():
            print ("clear cancelled")
            break
        else:
            print ("invalid input")

def switch(choice):
    global currentAssigningState
    if choice in assigningState:
        currentAssigningState = choice
        return True
    return False

def switchCommand(args):
    choice = args[1]

    if currentAssigningState == choice:
        print(f"{choice} already set")
        return

    if switch(choice):
        print(f"{choice} set, tickets will now be assigned in {choice}")
    else:
        print(f"unknown mode: {choice}")

#manual commands-------------------------------------------------------------------------
def delTicketCommand (args):
    name, room, row, seat = args[1], int(args[2]), int(args[3]), int(args[4])
    deleteTicket(name, room, row, seat)

def ticketCommand(args):
    name, room, row, seat = args[1], int(args[2]), int(args[3]), int(args[4])
    createTicket(name, room, row, seat)

def settingsCommand(args):
    facility, N_ofRooms, N_ofRows, N_ofSeats = args[1], int(args[2]), int(args[3]), int(args[4])
    setSettings (facility, N_ofRooms, N_ofRows, N_ofSeats)

#auto commands------------------------------------------------------------------------------
def autoTicketCommand (args):
    args = [arg for arg in args if arg.strip()]

    if len(args) > 2:
        print ("Error: ticketing is set in auto")
        return

    name = args[1]
    for room in range(1, numberOfRooms + 1):
        for row in range(1, numberOfRows + 1):
            for seat in range(1, numberOfSeats + 1):
                if not isSeatTaken(room, row, seat):
                    createTicket(name, room, row, seat)
                    return
    print(f"Error: {facilityName} is full, no more vacant seats")

def autoDeleteCommand (args):
    args = [arg for arg in args if arg.strip()]

    if len(args) > 2:
        print ("Error: deleting is set in auto")
        return

    matching = []
    for ticket in tickets:
       if ticket["name"] == args[1]:
           matching.append(ticket)
    if len(matching) == 0:
        print ("Error: Ticket does not exist")
        return
    else:
        if len(matching) == 1:
            print ("ticket deleted")
        else:
            print (f"{len(matching)} tickets deleted")

        for ticket in matching:
            tickets.remove(ticket)

#autoRandom commands------------------------------------------------------------------------
def randomTicketCommand(args):
    args = [arg for arg in args if arg.strip()]

    if len(args) > 2:
        print ("Error: ticketing is set in auto Random")
        return

    available = [
        (room, row, seat)
        for room in range(1, numberOfRooms + 1)
        for row in range(1, numberOfRows + 1)
        for seat in range(1, numberOfSeats + 1)
        if not isSeatTaken(room, row, seat)
    ]

    if not available:
        print(f"Error: {facilityName} is full, no more vacant seats")
        return

    room, row, seat = random.choice(available)
    createTicket(args[1], room, row, seat)

commandDictionary = {
    "settings" : settingsCommand,
    "ticket" : [ticketCommand, autoTicketCommand, randomTicketCommand],
    "--ticket": [delTicketCommand, autoDeleteCommand, autoDeleteCommand], #AutoRandom is also auto, so just delete in auto, randomDelete should not be available
    "clear": clearAllCommand,
    "display": display,
    "displayAvailable": displayAvailableSeats,
    "switch": switchCommand
}