device_list = []
ALLOWED_STATUSES = ["online", "offline", "under maintenance"]


def find_device(device_name):
    """Loops through device_list and returns the matching device dict,
    or None if nothing matches. Used by a few other functions below so
    I don't repeat the same loop everywhere."""
    for device in device_list:
        if device["name"].lower() == device_name.lower():
            return device
    return None


def add_new_device():
    """Asks the user for a device name and a room, then adds it to the list.
    New devices always start as 'offline' until someone updates them."""
    name = input("Enter device name: ").strip()
    room = input("Enter room / location: ").strip()

    if name == "" or room == "":
        print("Device name and room can't be empty. Nothing was added.")
        return

    if find_device(name) is not None:
        print(f"A device called '{name}' already exists. Try a different name.")
        return

    new_device = {"name": name, "room": room, "status": "offline"}
    device_list.append(new_device)
    print(f"Added '{name}' in {room}, status set to offline by default.")


def change_device_status():
    """Lets the user pick a device by name and update its status."""
    name = input("Which device do you want to update? ").strip()
    device = find_device(name)

    if device is None:
        print(f"Couldn't find a device named '{name}'.")
        return

    print("Available statuses:", ", ".join(ALLOWED_STATUSES))
    new_status = input("Enter new status: ").strip().lower()

    if new_status not in ALLOWED_STATUSES:
        print("That's not a valid status, so nothing was changed.")
        return

    old_status = device["status"]
    device["status"] = new_status
    print(f"'{device['name']}' status changed from {old_status} to {new_status}.")


def show_all_devices():
    """Prints every device currently stored, in a simple table format."""
    if len(device_list) == 0:
        print("No devices have been added yet.")
        return

    print("\nDEVICE NAME          ROOM             STATUS")
    print("-" * 50)
    for device in device_list:
        print(device["name"].ljust(20), device["room"].ljust(16), device["status"])
    print()


def search_for_device():
    """Asks for a device name and shows its details if found."""
    name = input("Type the device name to search for: ").strip()
    device = find_device(name)

    if device is None:
        print(f"No device found matching '{name}'.")
        return

    print(f"\nName: {device['name']}")
    print(f"Room: {device['room']}")
    print(f"Status: {device['status']}\n")


def show_menu():
    print("\n===== Bright Minds Academy - Device Manager =====")
    print("1) Add a new device")
    print("2) Update a device's status")
    print("3) View all devices")
    print("4) Search for a device")
    print("5) Quit")


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_new_device()
        elif choice == "2":
            change_device_status()
        elif choice == "3":
            show_all_devices()
        elif choice == "4":
            search_for_device()
        elif choice == "5":
            print("Closing the program, bye!")
            break
        else:
            print("Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()