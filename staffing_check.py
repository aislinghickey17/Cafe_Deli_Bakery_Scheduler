# Import information from existing files

from employees import employees

from availability import check_availability

from staffing import staffing_requirements, lunch_staffing

# Function to check staffing availability

def check_staffing(day):

    available_employees = []

    # Find employees available on this day

    for employee in employees:

        if check_availability(employee, day):

            available_employees.append(employee)

    # Count available employees

    available_count = len(available_employees)

    # Calculate staffing requirements

    normal_required = sum(staffing_requirements.values())

    lunch_required = sum(lunch_staffing.values())

    # Display results

    print("\nStaffing Check for", day)

    print("Available Employees:", available_count)

    print("Normal Staffing Required:", normal_required)

    print("Lunchtime Staffing Required:", lunch_required)

    # Check normal staffing

    if available_count < normal_required:

        shortage = normal_required - available_count

        print("WARNING: Normal staffing shortage of",

              shortage, "employees")

    else:

        print("Normal staffing: Sufficient employees available")

    # Check lunchtime staffing

    if available_count < lunch_required:

        shortage = lunch_required - available_count

        print("WARNING: Lunchtime staffing shortage of",

              shortage, "employees")

    else:

        print("Lunchtime staffing: Sufficient employees available")

# Test Days of the week

if __name__ == "__main__":
    check_staffing("Monday")
    check_staffing("Tuesday")
    check_staffing("Wednesday")
    check_staffing("Thursday")
    check_staffing("Friday")
    check_staffing("Saturday")
    check_staffing("Sunday")