import csv
from datetime import date, datetime, timedelta
from pathlib import Path

from storage import load_data, save_data

from validators import (
    validate_text,
    validate_amount,
    validate_date,
    validate_interval,
    validate_condition
)


BASE_DIR = Path(__file__).resolve().parent
EXPORT_DIR = BASE_DIR / "exports"


class EquipmentMaintenanceManager:

    def __init__(self):
        self.data = load_data()

    def save(self):
        save_data(self.data)

    @staticmethod
    def generate_id(records, prefix):
        numbers = []

        for record in records:
            record_id = record.get("id", "")

            if record_id.startswith(prefix):
                try:
                    numbers.append(
                        int(record_id[len(prefix):])
                    )
                except ValueError:
                    continue

        return f"{prefix}{max(numbers, default=0) + 1:03d}"

    def find_equipment(self, equipment_id):
        return next(
            (
                item for item in self.data["equipment"]
                if item["id"] == equipment_id
            ),
            None
        )

    # ---------------- EQUIPMENT MANAGEMENT ----------------

    def add_equipment(
        self,
        name,
        serial_number,
        department,
        purchase_date,
        purchase_cost,
        maintenance_interval
    ):
        name = validate_text(name, "Equipment name")

        serial_number = validate_text(
            serial_number, "Serial number"
        ).upper()

        department = validate_text(
            department, "Department"
        )

        purchase_date = validate_date(
            purchase_date, "Purchase date"
        )

        if purchase_date > date.today().isoformat():
            raise ValueError("Purchase date cannot be in the future.")

        purchase_cost = validate_amount(
            purchase_cost, "Purchase cost"
        )

        maintenance_interval = validate_interval(
            maintenance_interval
        )

        if any(
            item["serial_number"] == serial_number
            for item in self.data["equipment"]
        ):
            raise ValueError("Serial number already exists.")

        next_maintenance = (
            datetime.strptime(purchase_date, "%Y-%m-%d").date()
            + timedelta(days=maintenance_interval)
        ).isoformat()

        equipment = {
            "id": self.generate_id(
                self.data["equipment"], "EQP"
            ),
            "name": name,
            "serial_number": serial_number,
            "department": department,
            "purchase_date": purchase_date,
            "purchase_cost": purchase_cost,
            "maintenance_interval": maintenance_interval,
            "last_maintenance": None,
            "next_maintenance": next_maintenance,
            "condition": "Good",
            "status": "Active"
        }

        self.data["equipment"].append(equipment)
        self.save()

        return equipment

    def list_equipment(self):
        return self.data["equipment"]

    def search_equipment(self, keyword):
        keyword = keyword.strip().lower()

        if not keyword:
            return []

        return [
            item
            for item in self.data["equipment"]
            if keyword in item["name"].lower()
            or keyword in item["serial_number"].lower()
            or keyword in item["department"].lower()
            or keyword in item["id"].lower()
        ]

    def update_condition(self, equipment_id, condition):
        equipment = self.find_equipment(equipment_id)

        if not equipment:
            raise ValueError("Equipment not found.")

        condition = validate_condition(condition)

        if equipment["status"] == "Retired":
            raise ValueError("Retired equipment cannot be updated.")

        equipment["condition"] = condition

        self.save()

        return equipment

    def retire_equipment(self, equipment_id):
        equipment = self.find_equipment(equipment_id)

        if not equipment:
            raise ValueError("Equipment not found.")

        equipment["status"] = "Retired"
        equipment["condition"] = "Retired"

        self.save()

        return equipment

    # ---------------- MAINTENANCE MANAGEMENT ----------------

    def record_maintenance(
        self,
        equipment_id,
        service_date,
        description,
        technician,
        cost
    ):
        equipment = self.find_equipment(equipment_id)

        if not equipment:
            raise ValueError("Equipment not found.")

        if equipment["status"] == "Retired":
            raise ValueError(
                "Cannot record maintenance for retired equipment."
            )

        service_date = validate_date(
            service_date, "Service date"
        )

        if service_date > date.today().isoformat():
            raise ValueError("Service date cannot be in the future.")

        description = validate_text(
            description, "Service description"
        )

        technician = validate_text(
            technician, "Technician name"
        )

        cost = validate_amount(cost, "Service cost")

        if (
            equipment["last_maintenance"]
            and service_date < equipment["last_maintenance"]
        ):
            raise ValueError(
                "Service date cannot be before the previous maintenance."
            )

        maintenance = {
            "id": self.generate_id(
                self.data["maintenance"], "MNT"
            ),
            "equipment_id": equipment_id,
            "service_date": service_date,
            "description": description,
            "technician": technician,
            "cost": cost
        }

        equipment["last_maintenance"] = service_date

        next_date = (
            datetime.strptime(
                service_date, "%Y-%m-%d"
            ).date()
            + timedelta(
                days=equipment["maintenance_interval"]
            )
        )

        equipment["next_maintenance"] = next_date.isoformat()

        if equipment["condition"] == "Under Maintenance":
            equipment["condition"] = "Good"

        self.data["maintenance"].append(maintenance)
        self.save()

        return maintenance

    def maintenance_history(self, equipment_id=None):
        records = self.data["maintenance"]

        if equipment_id:
            records = [
                item for item in records
                if item["equipment_id"] == equipment_id
            ]

        return sorted(
            records,
            key=lambda item: item["service_date"],
            reverse=True
        )

    # ---------------- MAINTENANCE SCHEDULE ----------------

    def maintenance_schedule(self):
        today = date.today()

        records = []

        for equipment in self.data["equipment"]:
            if equipment["status"] != "Active":
                continue

            next_date = datetime.strptime(
                equipment["next_maintenance"],
                "%Y-%m-%d"
            ).date()

            days_remaining = (next_date - today).days

            if days_remaining < 0:
                status = "Overdue"
            elif days_remaining <= 7:
                status = "Due Soon"
            else:
                status = "Upcoming"

            records.append({
                "equipment_id": equipment["id"],
                "name": equipment["name"],
                "department": equipment["department"],
                "next_maintenance": equipment["next_maintenance"],
                "days_remaining": days_remaining,
                "status": status
            })

        return sorted(
            records,
            key=lambda item: item["next_maintenance"]
        )

    # ---------------- REPORTS ----------------

    def generate_report(self):
        equipment = self.data["equipment"]
        maintenance = self.data["maintenance"]

        active = sum(
            1 for item in equipment
            if item["status"] == "Active"
        )

        retired = sum(
            1 for item in equipment
            if item["status"] == "Retired"
        )

        total_purchase_cost = sum(
            item["purchase_cost"] for item in equipment
        )

        total_service_cost = sum(
            item["cost"] for item in maintenance
        )

        conditions = {}

        for item in equipment:
            condition = item["condition"]

            conditions[condition] = (
                conditions.get(condition, 0) + 1
            )

        return {
            "total_equipment": len(equipment),
            "active_equipment": active,
            "retired_equipment": retired,
            "total_maintenance": len(maintenance),
            "purchase_cost": round(total_purchase_cost, 2),
            "service_cost": round(total_service_cost, 2),
            "conditions": conditions
        }

    # ---------------- CSV EXPORT ----------------

    def export_maintenance(self):
        EXPORT_DIR.mkdir(exist_ok=True)

        file_path = EXPORT_DIR / "maintenance_history.csv"

        with open(
            file_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Maintenance ID",
                "Equipment ID",
                "Equipment Name",
                "Serial Number",
                "Department",
                "Service Date",
                "Description",
                "Technician",
                "Cost"
            ])

            for record in self.data["maintenance"]:
                equipment = self.find_equipment(
                    record["equipment_id"]
                )

                writer.writerow([
                    record["id"],
                    record["equipment_id"],
                    equipment["name"] if equipment else "Unknown",
                    equipment["serial_number"] if equipment else "Unknown",
                    equipment["department"] if equipment else "Unknown",
                    record["service_date"],
                    record["description"],
                    record["technician"],
                    record["cost"]
                ])

        return file_path
