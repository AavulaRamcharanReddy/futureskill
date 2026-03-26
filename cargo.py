# Simple Cargo Tracking System (Foundation for Algorand Integration)

import uuid

# In-memory database (temporary)
shipments = {}


class Shipment:
    def __init__(self, sender, receiver, origin, destination):
        self.id = str(uuid.uuid4())[:8]
        self.sender = sender
        self.receiver = receiver
        self.origin = origin
        self.destination = destination
        self.status = "Created"

    def update_status(self, new_status):
        self.status = new_status

    def __str__(self):
        return f"""
Shipment ID: {self.id}
Sender: {self.sender}
Receiver: {self.receiver}
From: {self.origin} → To: {self.destination}
Status: {self.status}
"""


def create_shipment():
    sender = input("Enter sender name: ")
    receiver = input("Enter receiver name: ")
    origin = input("Enter origin: ")
    destination = input("Enter destination: ")

    shipment = Shipment(sender, receiver, origin, destination)
    shipments[shipment.id] = shipment

    print("\n✅ Shipment Created Successfully!")
    print(shipment)


def track_shipment():
    shipment_id = input("Enter Shipment ID: ")

    if shipment_id in shipments:
        print(shipments[shipment_id])
    else:
        print("❌ Shipment not found!")


def update_shipment():
    shipment_id = input("Enter Shipment ID: ")

    if shipment_id in shipments:
        new_status = input("Enter new status (In Transit / Delivered): ")
        shipments[shipment_id].update_status(new_status)
        print("✅ Status Updated!")
    else:
        print("❌ Shipment not found!")


def cancel_shipment():
    shipment_id = input("Enter Shipment ID: ")

    if shipment_id in shipments:
        shipments[shipment_id].update_status("Cancelled")
        print("⚠️ Shipment Cancelled!")
    else:
        print("❌ Shipment not found!")


def menu():
    while True:
        print("\n=== Cargo Tracking System ===")
        print("1. Create Shipment")
        print("2. Track Shipment")
        print("3. Update Status")
        print("4. Cancel Shipment")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            create_shipment()
        elif choice == "2":
            track_shipment()
        elif choice == "3":
            update_shipment()
        elif choice == "4":
            cancel_shipment()
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("❌ Invalid choice!")


if __name__ == "__main__":
    menu()