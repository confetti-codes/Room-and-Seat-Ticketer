import generalModule

print ("Room and Seat Ticketer")

#add considerations for mode/state in the loop

while True:
    prompt = "> " if generalModule.facilityName is None else f"{generalModule.facilityName}> "
    command = input(prompt)

    split_command = command.split(" ")

    if split_command[0].casefold() == "exit":
        break

    if split_command[0] not in generalModule.commandDictionary:
        print("Error: invalid command")
    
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