import generalModule

print ("Room and Seat Ticketer")

while True:
    prompt = "> " if generalModule.facilityName is None else f"{generalModule.facilityName}> "
    command = input(prompt)

    split_command = command.split(" ")

    if split_command[0].casefold() == "exit":
        break

    if split_command[0] not in generalModule.commandDictionary:
        print("Error: invalid command")
        continue

    if (
    split_command[0] in generalModule.commandDictionary
    and split_command[0].casefold() != "settings"
    and (
        generalModule.numberOfRooms is None
        or generalModule.numberOfRows is None
        or generalModule.numberOfSeats is None
        or generalModule.facilityName is None
        )):
            print("Error: unassigned or invalid setting variables")
            print("set settings first: 'settings <facilityName> <n of rooms> <n of rows> <n of seats>")
            continue
    
    for k,v in generalModule.commandDictionary.items():
        if split_command[0].casefold() == k.casefold():
            if len(split_command) == 1:
                generalModule.tryFunc(v)
                break
            if isinstance(generalModule.commandDictionary[k], list):
                generalModule.tryFunc (v[generalModule.assigningState.index(generalModule.currentAssigningState)], split_command)
                break
            generalModule.tryFunc(v, split_command)
            break        