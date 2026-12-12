from datetime import date

from maintenance_manager import EquipmentMaintenanceManager


manager = EquipmentMaintenanceManager()


def separator():
    print("=" * 65)


def show_menu():
    separator()
    print("       DIGITAL EQUIPMENT MAINTENANCE MANAGER")
    separator()

    print("1. Register Equipment")
    print("2. View All Equipment")
    print("3. Search Equipment")
    print("4. Update Equipment Condition")
    print("5. Retire Equipment")
    print("6. Record Maintenance")
    print("7. View Maintenance History")
    print("8. View Maintenance Schedule")
    print("9. Generate Equipment Report")
    print("10. Export Maintenance History")
    print("0. Exit")

    separator()


def register_equipment():
    print("\nREGISTER EQUIPMENT")

    name = input("Equipment Name: ")
    serial = input("Serial Number: ")
    department = input("Department: ")
    purchase_date = input("Purchase Date (YYYY-MM-DD): ")
    purchase_cost = input("Purchase Cost (₹): ")
    interval = input("Maintenance Interval (Days): ")

    equipment = manager.add_equipment(
        name,
        serial,
        department,
        purchase_date,
        purchase_cost,
        interval
    )

    print("Equipment registered successfully!")
    print("Equipment ID:", equipment["id"])
    print("Next Maintenance:", equipment["next_maintenance"])


def view_equipment():
    records = manager.list_equipment()

    if not records:
        print("No equipment registered.")
        return

    print("\nEQUIPMENT RECORDS")

    for item in records:
        print(f"""
Equipment ID       : {item['id']}
Name               : {item['name']}
Serial Number      : {item['serial_number']}
Department         : {item['department']}
Purchase Date      : {item['purchase_date']}
Purchase Cost      : ₹{item['purchase_cost']:.2f}
Last Maintenance   : {item['last_maintenance'] or 'Not Recorded'}
Next Maintenance   : {item['next_maintenance']}
Condition          : {item['condition']}
Status             : {item['status']}
""")
        separator()


def search_equipment():
    keyword = input("Enter name, serial number or department: ")

    records = manager.search_equipment(keyword)

    if not records:
        print("No matching equipment found.")
        return

    for item in records:
        print(
            f"{item['id']} | {item['name']} | "
            f"{item['serial_number']} | "
            f"{item['department']} | "
            f"{item['condition']}"
        )


def update_condition():
    equipment_id = input("Equipment ID: ")

    print(
        "Conditions: Good, Needs Repair, "
        "Under Maintenance, Retired"
    )

    condition = input("New Condition: ")

    manager.update_condition(
        equipment_id, condition
    )

    print("Equipment condition updated successfully!")


def retire_equipment():
    equipment_id = input("Equipment ID: ")

    item = manager.retire_equipment(equipment_id)

    print(
        f"{item['name']} has been marked as retired."
    )


def record_maintenance():
    print("\nRECORD MAINTENANCE")

    equipment_id = input("Equipment ID: ")

    service_date = input(
        f"Service Date (YYYY-MM-DD, default {date.today()}): "
    ).strip()

    if not service_date:
        service_date = date.today().isoformat()

    description = input("Service Description: ")
    technician = input("Technician Name: ")
    cost = input("Service Cost (₹): ")

    record = manager.record_maintenance(
        equipment_id,
        service_date,
        description,
        technician,
        cost
    )

    print("Maintenance recorded successfully!")
    print("Maintenance ID:", record["id"])
    print(f"Service Cost: ₹{record['cost']:.2f}")


def view_history():
    equipment_id = input(
        "Equipment ID (press Enter for all): "
    ).strip()

    records = manager.maintenance_history(
        equipment_id or None
    )

    if not records:
        print("No maintenance history found.")
        return

    for item in records:
        equipment = manager.find_equipment(
            item["equipment_id"]
        )

        print(f"""
Maintenance ID : {item['id']}
Equipment      : {equipment['name'] if equipment else 'Unknown'}
Service Date   : {item['service_date']}
Description    : {item['description']}
Technician     : {item['technician']}
Cost           : ₹{item['cost']:.2f}
""")
        separator()


def view_schedule():
    records = manager.maintenance_schedule()

    if not records:
        print("No equipment maintenance schedules found.")
        return

    print("\nMAINTENANCE SCHEDULE")

    for item in records:
        print(f"""
Equipment ID    : {item['equipment_id']}
Equipment Name  : {item['name']}
Department      : {item['department']}
Next Maintenance: {item['next_maintenance']}
Days Remaining  : {item['days_remaining']}
Status          : {item['status']}
""")
        separator()


def generate_report():
    report = manager.generate_report()

    print("\nEQUIPMENT MAINTENANCE REPORT")
    separator()

    print("Total Equipment:", report["total_equipment"])
    print("Active Equipment:", report["active_equipment"])
    print("Retired Equipment:", report["retired_equipment"])
    print("Maintenance Records:", report["total_maintenance"])

    print(
        f"Total Purchase Cost: ₹{report['purchase_cost']:.2f}"
    )

    print(
        f"Total Maintenance Cost: ₹{report['service_cost']:.2f}"
    )

    print("\nEquipment Conditions:")

    for condition, count in report["conditions"].items():
        print(f"{condition}: {count}")

    separator()


def export_history():
    path = manager.export_maintenance()

    print("Maintenance history exported successfully!")
    print("File:", path)


def main():
    actions = {
        "1": register_equipment,
        "2": view_equipment,
        "3": search_equipment,
        "4": update_condition,
        "5": retire_equipment,
        "6": record_maintenance,
        "7": view_history,
        "8": view_schedule,
        "9": generate_report,
        "10": export_history
    }

    while True:
        show_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("Thank you for using Equipment Maintenance Manager!")
            break

        action = actions.get(choice)

        if action:
            try:
                action()
            except (ValueError, RuntimeError) as error:
                print("\nError:", error)
            except OSError as error:
                print("\nFile operation error:", error)
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
