# Import employee information

from employees import employees

# Import availability checker

from availability import check_availability

# Import staffing requirements

from staffing import staffing_requirements, lunch_staffing

# Count available employees trained in each work area

def count_staff_by_area(day):
    area_counts = {
        "Kitchen": 0,
        "Deli/Bakery": 0,
        "Front of House": 0,
        "Washing/Cleaning": 0
    }
    for employee in employees:
        if check_availability(employee, day):

            # Count each area the employee is trained in

            for skill in employee["skills"]:
                if skill in area_counts:
                    area_counts[skill] += 1
    return area_counts

# Check potential staffing availability by work area

def check_area_staffing(day):
    available_staff = count_staff_by_area(day)
    print("\nPOTENTIAL STAFFING AVAILABILITY:", day)
    print("--------------------------------")
    print("\nNORMAL STAFFING REQUIREMENTS")
    for area, required in staffing_requirements.items():
        available = available_staff[area]
        print(
            area,
            "- Required:", required,
            "- Trained & Available:", available
        )
        if available < required:
            shortage = required - available
            print(
                "WARNING:",
                area,
                "potential shortage of",
                shortage,
                "employee(s)"
            )
    print("\nLUNCHTIME STAFFING REQUIREMENTS")
    for area, required in lunch_staffing.items():
        available = available_staff[area]
        print(
            area,
            "- Required:", required,
            "- Trained & Available:", available
        )

        if available < required:
            shortage = required - available
            print(
                "WARNING:",
                area,
                "potential shortage of",
                shortage,
                "employee(s)"
            )

# Test staffing availability

if __name__ == "__main__":
    days = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]
    for day in days:
        check_area_staffing(day)