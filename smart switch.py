switches = ["Living Room Light", "Kitchen Light", "Fan", "AC"]

def show_status(state):
    print(f"\nState: {state} | Binary: {bin(state)[2:].zfill(4)}")
    for i in range(len(switches)):
        if state & (1 << i):
            print(f"Switch {i} ({switches[i]}): ON")
        else:
            print(f"Switch {i} ({switches[i]}): OFF")

current_state = int(input("Enter initial switch state (0 to 15): "))
show_status(current_state)

on = int(input("\nSwitch to turn ON (0-3): "))
current_state = current_state | (1 << on)
show_status(current_state)

off = int(input("\nSwitch to turn OFF (0-3): "))
current_state = current_state & ~(1 << off)
show_status(current_state)

toggle = int(input("\nSwitch to TOGGLE (0-3): "))
current_state = current_state ^ (1 << toggle)
show_status(current_state)