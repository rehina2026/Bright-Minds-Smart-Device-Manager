"""
Bright Minds Academy - Smart Device Manager
A console-based program for maintaining a temporary register of classroom devices.
Data is held in memory and is reset when the program closes.
"""

device_list = []
ALLOWED_STATUSES = ("online", "offline", "under maintenance")


def find_device(device_name):
    """Return a device whose name matches, ignoring letter case; otherwise None."""
    search_name = device_name.strip().casefold()
    for device in device_list:
        if device["name"].casefold() == search_name:
            return device
    return None


def add_new_device():
    """Collect and validate a device name and room before storing a new record."""
    name = input("Enter device name: ").strip()
    room = input("Enter room / location: ").strip()

    if not name or not room:
        print("Device name and room cannot be empty. Nothing was added.")
        return

    if find_device(name) is not None:
        print(f"A device named '{name}' already exists. Nothing was added.")
        return

    device = {"name": name, "room": room, "status": "offline"}
    device_list.append(device)
    print(f"Added '{name}' in '{room}'. Initial status: offline.")


def change_device_status():
    """Find an existing device and update it to one of the permitted statuses."""
    name = input("Enter the device name to update: ").strip()
    if not name:
        print("Device name cannot be empty.")
        return

    device = find_device(name)
    if device is None:
        print(f"No device named '{name}' was found.")
        return

    print("Permitted statuses:", ", ".join(ALLOWED_STATUSES))
    new_status = input("Enter the new status: ").strip().casefold()

    if new_status not in ALLOWED_STATUSES:
        print("Invalid status. The device status has not been changed.")
        return

    old_status = device["status"]
    device["status"] = new_status
    print(f"'{device['name']}' changed from '{old_status}' to '{new_status}'.")


def show_all_devices():
    """Display all stored devices, or a message when the register is empty."""
    if not device_list:
        print("No devices have been registered yet.")
        return

    print("\n{:<25} {:<20} {}".format("DEVICE NAME", "ROOM / LOCATION", "STATUS"))
    print("-" * 68)
    for device in device_list:
        print("{:<25} {:<20} {}".format(
            device["name"], device["room"], device["status"]
        ))
    print()


def search_for_device():
    """Display the location and status of a device found by its name."""
    name = input("Enter the device name to search for: ").strip()
    if not name:
        print("Search name cannot be empty.")
        return

    device = find_device(name)
    if device is None:
        print(f"No device found matching '{name}'.")
        return

    print(f"Name: {device['name']}")
    print(f"Room: {device['room']}")
    print(f"Status: {device['status']}")


def show_menu():
    """Display the available operations."""
    print("\n=== BRIGHT MINDS ACADEMY: SMART DEVICE MANAGER ===")
    print("1. Add a new device")
    print("2. Update device status")
    print("3. View all devices")
    print("4. Search for a device")
    print("5. Exit")


def main():
    """Run the menu repeatedly until the user selects Exit."""
    while True:
        show_menu()
        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            add_new_device()
        elif choice == "2":
            change_device_status()
        elif choice == "3":
            show_all_devices()
        elif choice == "4":
            search_for_device()
        elif choice == "5":
            print("Program closed. Goodbye.")
            break
        else:
            print("Invalid menu option. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
