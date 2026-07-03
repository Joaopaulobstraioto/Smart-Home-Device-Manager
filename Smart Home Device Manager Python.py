# =============================================================
# Smart Home Device Manager
# Bright Minds Academy - Classroom Device Management System
# =============================================================

import datetime

# List of dictionaries to store all device information
devices = []


# -------------------------------------------------------------
# FUNCTION 1: Add a new device
# -------------------------------------------------------------
def add_device(name, room):

    # Validation: check that neither field is blank
    if not name.strip() or not room.strip():
        print("\n[ERROR] Device name and room location cannot be empty.\n")
        return

    # Validation: check that the device does not already exist
    for device in devices:
        if device['name'].lower() == name.strip().lower():
            print(f"\n[ERROR] A device named '{name}' already exists.\n")
            return

    # Create and store the new device
    new_device = {
        'name': name.strip(),
        'room': room.strip(),
        'status': 'offline',
        'last_updated': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    devices.append(new_device)
    print(f"\n[SUCCESS] '{name.strip()}' added to '{room.strip()}' with status 'offline'.\n")


# -------------------------------------------------------------
# FUNCTION 2: Update device status
# -------------------------------------------------------------
def update_status(name, status):

    valid_statuses = ['online', 'offline', 'under maintenance']

    # Validation: check the status is one of the three valid options
    if status.strip().lower() not in valid_statuses:
        print(f"\n[ERROR] '{status}' is not valid. Choose: online | offline | under maintenance\n")
        return

    # Search for the device and update it
    for device in devices:
        if device['name'].lower() == name.strip().lower():
            device['status'] = status.strip().lower()
            device['last_updated'] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"\n[SUCCESS] '{device['name']}' status updated to '{device['status']}'.\n")
            return

    print(f"\n[ERROR] No device named '{name}' was found.\n")


# -------------------------------------------------------------
# FUNCTION 3: View all devices
# -------------------------------------------------------------
def view_devices():

    if not devices:
        print("\n[INFO] No devices are currently registered.\n")
        return

    print("\n" + "=" * 70)
    print(f"  {'NAME':<22} {'ROOM':<18} {'STATUS':<20} {'LAST UPDATED'}")
    print("=" * 70)
    for device in devices:
        print(f"  {device['name']:<22} {device['room']:<18} {device['status']:<20} {device['last_updated']}")
    print("=" * 70 + "\n")


# -------------------------------------------------------------
# FUNCTION 4: Search for a device
# -------------------------------------------------------------
def search_device(name):

    # Validation: check the search field is not blank
    if not name.strip():
        print("\n[ERROR] Please enter a device name to search for.\n")
        return

    for device in devices:
        if device['name'].lower() == name.strip().lower():
            print("\n" + "=" * 42)
            print(f"  Name:         {device['name']}")
            print(f"  Room:         {device['room']}")
            print(f"  Status:       {device['status']}")
            print(f"  Last Updated: {device['last_updated']}")
            print("=" * 42 + "\n")
            return

    print(f"\n[INFO] No device named '{name.strip()}' was found.\n")


# -------------------------------------------------------------
# MENU
# -------------------------------------------------------------
def display_menu():
    print("\n" + "=" * 42)
    print("   BRIGHT MINDS ACADEMY")
    print("   Smart Device Manager")
    print("=" * 42)
    print("  1. Add New Device")
    print("  2. Update Device Status")
    print("  3. View All Devices")
    print("  4. Search for a Device")
    print("  5. Exit")
    print("=" * 42)


# -------------------------------------------------------------
# MAIN
# -------------------------------------------------------------
def main():
    print("\nWelcome to the Bright Minds Academy Smart Device Manager!")

    while True:
        display_menu()
        choice = input("  Enter your choice (1-5): ").strip()

        if choice == '1':
            name = input("  Device name: ")
            room = input("  Room location: ")
            add_device(name, room)

        elif choice == '2':
            name = input("  Device name to update: ")
            status = input("  New status (online / offline / under maintenance): ")
            update_status(name, status)

        elif choice == '3':
            view_devices()

        elif choice == '4':
            name = input("  Device name to search: ")
            search_device(name)

        elif choice == '5':
            print("\nGoodbye!\n")
            break

        else:
            print("\n[ERROR] Invalid choice. Please enter a number between 1 and 5.\n")


if __name__ == "__main__":
    main()