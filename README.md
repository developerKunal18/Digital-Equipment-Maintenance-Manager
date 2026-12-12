# Digital Equipment Maintenance Manager

## Project Description

The Digital Equipment Maintenance Manager is a Python-based application designed to organize equipment records and maintenance activities.

It helps schools, colleges, laboratories, offices, and businesses maintain equipment information, schedule preventive maintenance, record repair history, and monitor maintenance expenses.

## Features

- Equipment registration.
- Serial number management.
- Department-wise equipment records.
- Purchase date and cost tracking.
- Preventive maintenance scheduling.
- Maintenance history management.
- Technician information.
- Equipment condition tracking.
- Overdue maintenance identification.
- Maintenance expense calculation.
- Equipment reports.
- CSV export.

## Technologies Used

- Python
- JSON
- CSV
- Object-Oriented Programming
- File Handling
- DateTime
- Input Validation

## Project Structure

```text
Equipment_Maintenance_Manager/
│
├── main.py
├── maintenance_manager.py
├── storage.py
├── validators.py
├── data/
│   └── .gitkeep
├── exports/
│   └── .gitkeep
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Equipment_Maintenance_Manager.git
```

### Step 2: Open the project directory

```bash
cd Equipment_Maintenance_Manager
```

### Step 3: Create a virtual environment (optional)

```bash
python -m venv venv
```

### Step 4: Activate the environment

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### Step 5: Run the application

```bash
python main.py
```

No external packages are required.

## Application Workflow

1. Register equipment.
2. Enter its serial number and department.
3. Enter the purchase date and maintenance interval.
4. View the automatically calculated next maintenance date.
5. Record maintenance whenever service is completed.
6. Update the equipment condition.
7. View upcoming and overdue maintenance.
8. Generate maintenance reports.
9. Export maintenance history to CSV.

## Example

Equipment Name: Computer Lab Desktop

Serial Number: CPU-001

Department: Computer Department

Purchase Cost: ₹35,000

Maintenance Interval: 90 Days

The application calculates the next maintenance date using the purchase date and the maintenance interval.

When maintenance is recorded, the next maintenance date is recalculated from the service date.

## Maintenance Status

- **Upcoming:** Maintenance is more than seven days away.
- **Due Soon:** Maintenance is due within seven days.
- **Overdue:** The scheduled maintenance date has passed.

## Data Storage

Application records are stored in:

`data/maintenance_data.json`

Maintenance history exports are stored in:

`exports/maintenance_history.csv`

Personal equipment records and generated reports are excluded from Git.

## Important Notes

- This application is a local maintenance record manager.
- It does not automatically contact technicians or send notifications.
- Maintenance schedules use calendar-day intervals.
- Retired equipment is excluded from the maintenance schedule.
- Service costs are recorded as entered and are not automatically adjusted for taxes.

## Future Improvements

- Add a Tkinter graphical interface.
- Add maintenance reminder notifications.
- Generate PDF service reports.
- Add equipment photographs.
- Add QR code-based equipment identification.
- Add MySQL database integration.
- Add technician login functionality.
- Add department-wise dashboard charts.

## Learning Outcomes

This project demonstrates:

- Python classes and objects.
- JSON data storage.
- CSV file generation.
- CRUD operations.
- Date calculations.
- Input validation.
- Searching and filtering.
- Preventive maintenance scheduling.
- Expense calculations.
- Modular programming.
