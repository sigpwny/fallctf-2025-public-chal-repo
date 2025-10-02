from vm import VM

def run_chal(gadgets):
    vm = VM()
    while True:
        vm.printStack()
        print(f"Available gadgets: \n{"\n".join(f"{i}: {name}" for i, (name, _) in enumerate(gadgets))}")
        i = int(input("Which gadget do you want? "))
        if 0 <= i < len(gadgets):
            gadgets[i][1](vm)
        else:
            print(f"Invalid gadget index provided: {i}")
