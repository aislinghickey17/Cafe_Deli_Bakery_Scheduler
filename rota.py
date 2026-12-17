# CAFE / DELI / BAKERY EMPLOYEE SCHEDULER

from employees import employees
from availability import check_availability
from shifts import opening_hours, shift_patterns
from staffing import staffing_requirements, lunch_staffing

days = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]
weekly_rota = {day: [] for day in days}
sick_records = []

# ----------------------------------------
# TIME AND HOURS CALCULATIONS
# ----------------------------------------

def time_to_minutes(time_text):
    hours, minutes = map(int, time_text.split(":"))
    return hours * 60 + minutes

def calculate_working_hours(shift_hours):
    if shift_hours >= 8:
        break_hours = 1
    elif shift_hours >= 6:
        break_hours = 0.5
    else:
        break_hours = 0
    return shift_hours - break_hours

def calculate_weekly_hours(employee_id):
    total = 0
    for day in days:
        for shift in weekly_rota[day]:
            if shift["employee_id"] == employee_id:
                total += shift["hours"]
    return total

# ----------------------------------------
# ANNUAL LEAVE
# ----------------------------------------

def calculate_annual_leave_hours(employee):
    leave_days = [
        day for day in employee["unavailable_days"]
        if day in employee["available_days"]
        and employee["absence_reason"] == "Annual Leave"
    ]
    if employee["employment_type"] == "Full-time":
        daily_hours = 7.6
    else:
        daily_hours = 4
    return len(leave_days) * daily_hours

def calculate_credited_hours(employee):
    worked = calculate_weekly_hours(employee["id"])
    annual_leave = calculate_annual_leave_hours(employee)
    return worked + annual_leave

# ----------------------------------------
# SHIFT VALIDATION
# ----------------------------------------

def can_assign_shift(employee, day, shift_name, area):
    if day not in weekly_rota:
        return False
    if shift_name not in shift_patterns:
        return False
    if area not in employee["skills"]:
        return False
    if not check_availability(employee, day):
        return False
    start, finish = shift_patterns[shift_name]
    opening, closing = opening_hours[day]
    if start < opening or finish > closing:
        return False

    # Prevent overlapping shifts

    for existing in weekly_rota[day]:
        if existing["employee_id"] == employee["id"]:
            if (
                start < existing["finish"]
                and finish > existing["start"]
            ):
                return False
    duration = (
        time_to_minutes(finish) -
        time_to_minutes(start)
    ) / 60
    working_hours = calculate_working_hours(duration)
    current_hours = calculate_credited_hours(employee)
    maximum = employee["max_weekly_hours"]
    if current_hours + working_hours > maximum:
        return False
    return True

# ----------------------------------------
# ASSIGN EMPLOYEE TO SHIFT
# ----------------------------------------

def assign_shift(employee, day, shift_name, area):
    if not can_assign_shift(
        employee, day, shift_name, area
    ):
        return False
    start, finish = shift_patterns[shift_name]
    duration = (
        time_to_minutes(finish) -
        time_to_minutes(start)
    ) / 60
    working_hours = calculate_working_hours(duration)
    assignment = {
        "employee_id": employee["id"],
        "employee": employee["name"],
        "role": area,
        "primary_role": employee["role"],
        "shift": shift_name,
        "start": start,
        "finish": finish,
        "shift_hours": duration,
        "hours": working_hours
    }
    weekly_rota[day].append(assignment)
    return True

# ----------------------------------------
# STAFFING REQUIREMENTS
# ----------------------------------------

def get_requirement(area, hour):
    if 12 <= hour < 14:
        return lunch_staffing[area]
    return staffing_requirements[area]
def count_staff(day, area, hour):
    period_start = f"{hour:02d}:00"
    period_end = f"{hour + 1:02d}:00"
    count = 0
    for shift in weekly_rota[day]:
        if shift["role"] == area:
            if (
                shift["start"] <= period_start
                and shift["finish"] >= period_end
            ):
                count += 1
    return count

# ----------------------------------------
# CALCULATE COVERAGE IMPROVEMENT
# ----------------------------------------

def calculate_coverage_score(day, area, shift_name):
    start, finish = shift_patterns[shift_name]
    opening, closing = opening_hours[day]
    if start < opening or finish > closing:
        return 0
    score = 0
    start_hour = int(opening[:2])
    end_hour = int(closing[:2])
    for hour in range(start_hour, end_hour):
        period_start = f"{hour:02d}:00"
        period_end = f"{hour + 1:02d}:00"
        if start <= period_start and finish >= period_end:
            required = get_requirement(area, hour)
            working = count_staff(day, area, hour)
            if working < required:

                # Give opening and closing gaps
                # slightly higher priority
                if hour == start_hour or hour == end_hour - 1:
                    score += 2
                else:
                    score += 1
    return score

# ----------------------------------------
# FIND BEST ASSIGNMENT
# ----------------------------------------

def find_best_assignment(day, area):
    best_choice = None
    best_score = None
    for employee in employees:
        for shift_name in shift_patterns:
            if not can_assign_shift(
                employee, day, shift_name, area
            ):
                continue
            coverage = calculate_coverage_score(
                day, area, shift_name
            )
            if coverage == 0:
                continue
            credited = calculate_credited_hours(employee)
            remaining_target = max(
                0,
                employee["weekly_hours"] - credited
            )
            primary_bonus = (
                1 if employee["role"] == area else 0
            )
            score = (
                coverage,
                remaining_target,
                primary_bonus
            )
            if best_score is None or score > best_score:
                best_score = score
                best_choice = (
                    employee,
                    shift_name,
                    area
                )
    return best_choice, best_score

# ----------------------------------------
# GENERATE WEEKLY ROTA
# ----------------------------------------

def generate_weekly_rota():
    print("\nGENERATING WEEKLY ROTA")
    print("----------------------")
    for day in days:
        weekly_rota[day] = []
    sick_records.clear()
    for day in days:

        # Maximum attempts per day

        for attempt in range(100):
            best_assignment = None
            best_score = None
            for area in staffing_requirements:
                choice, score = find_best_assignment(
                    day, area
                )
                if choice is None:
                    continue
                if best_score is None or score > best_score:
                    best_score = score
                    best_assignment = choice
            if best_assignment is None:
                break
            employee, shift_name, area = best_assignment
            success = assign_shift(
                employee,
                day,
                shift_name,
                area
            )
            if not success:
                break
        print(
            day,
            "-",
            len(weekly_rota[day]),
            "shifts assigned"
        )

# ----------------------------------------
# DISPLAY WEEKLY ROTA
# ----------------------------------------

def display_rota():
    print("\nWEEKLY EMPLOYEE ROTA")
    print("====================")
    for day in days:
        print("\n" + day.upper())
        print("--------------------")
        shifts = sorted(
            weekly_rota[day],
            key=lambda x: x["start"]
        )
        if not shifts:
            print("No employees scheduled")
            continue
        for shift in shifts:
            print(
                shift["employee"],
                "|",
                shift["role"],
                "|",
                shift["start"],
                "-",
                shift["finish"],
                "|",
                round(shift["hours"], 1),
                "working hours"
            )

# ----------------------------------------
# EMPLOYEE HOURS SUMMARY
# ----------------------------------------

def employee_hours_summary():
    print("\nEMPLOYEE HOURS SUMMARY")
    print("======================")
    for employee in employees:
        worked = calculate_weekly_hours(employee["id"])
        leave = calculate_annual_leave_hours(employee)
        credited = worked + leave
        target = employee["weekly_hours"]
        difference = credited - target
        if credited > target:
            status = "ABOVE TARGET"
        elif credited < target:
            status = "BELOW TARGET"
        else:
            status = "TARGET MET"
        print(
            employee["name"],
            "| Target:", target,
            "| Worked:", round(worked, 1),
            "| Annual Leave:", round(leave, 1),
            "| Credited:", round(credited, 1),
            "| Difference:", round(difference, 1),
            "|", status
        )

# ----------------------------------------
# STAFFING COVERAGE REPORT
# ----------------------------------------

def check_daily_coverage():
    print("\nFINAL STAFFING COVERAGE REPORT")
    print("==============================")
    total_shortages = 0

    # Check each day of the week

    for day in days:
        opening, closing = opening_hours[day]
        start_hour = int(opening[:2])
        end_hour = int(closing[:2])
        daily_shortages = []

        # Check every hour the cafe is open

        for hour in range(start_hour, end_hour):

            # Check each work area

            for area in staffing_requirements:
                required = get_requirement(area, hour)
                working = count_staff(day, area, hour)
                shortage = max(0, required - working)
                if shortage > 0:
                    daily_shortages.append(
                        (
                            f"{hour:02d}:00",
                            area,
                            shortage
                        )
                    )
                    total_shortages += shortage

        # Display results for the day

        print("\n" + day.upper())
        if not daily_shortages:
            print("STATUS: Scheduled staffing requirements met")
        else:
            print("STATUS: Staffing shortages identified")
            for time, area, shortage in daily_shortages:
                print(
                    time,
                    "|",
                    area,
                    "| Missing:",
                    shortage
                )

    # Display total shortages for the week

    print(
        "\nTOTAL UNFILLED STAFF-HOUR POSITIONS:",
        total_shortages
    )
    if total_shortages == 0:
        print("All scheduled staffing requirements met")
    else:
        print("Manager review required")

# ----------------------------------------
# FIND EMPLOYEE BY NAME OR ID
# ----------------------------------------

def find_employee(user_input):
    user_input = user_input.strip().lower()
    for employee in employees:
        if (
            str(employee["id"]) == user_input
            or employee["name"].lower() == user_input
        ):
            return employee
    return None

# ----------------------------------------
# SICK LEAVE AND REPLACEMENT MANAGEMENT
# ----------------------------------------

def manager_sick_leave_update():
    print("\nMANAGER SICK LEAVE UPDATE")
    print("=========================")
    answer = input(
        "Record a sick absence? (yes/no): "
    ).strip().lower()
    if answer not in ["yes", "y"]:
        print("No sick leave recorded.")
        return

    # Display employees

    print("\nEMPLOYEE LIST")
    for employee in employees:
        print(employee["id"], "-", employee["name"])

    # Select sick employee

    sick_input = input(
        "\nEnter sick employee name or ID: "
    )

    sick_employee = find_employee(sick_input)
    if sick_employee is None:
        print("ERROR: Employee not found.")
        return

    print(
        "\nEmployee selected:",
        sick_employee["name"],
        "| ID:",
        sick_employee["id"]
    )

    confirm = input(
        "Is this the correct employee? (yes/no): "
    ).strip().lower()
    if confirm not in ["yes", "y"]:
        print("Sick leave update cancelled.")
        return

    # Select day

    day = input(
        "\nEnter day of sickness: "
    ).strip().title()
    if day not in weekly_rota:
        print("ERROR: Invalid day.")
        return

    # Find employee's scheduled shifts

    affected_shifts = [
        shift for shift in weekly_rota[day]
        if shift["employee_id"] == sick_employee["id"]
    ]
    if not affected_shifts:
        print(
            sick_employee["name"],
            "has no scheduled shift on",
            day
        )
        return

    # Display affected shifts

    print("\nSCHEDULED SHIFT(S)")
    for shift in affected_shifts:
        print(
            shift["role"],
            "|",
            shift["start"],
            "-",
            shift["finish"],
            "|",
            shift["hours"],
            "working hours"
        )
    confirm = input(
        "\nConfirm sick leave? (yes/no): "
    ).strip().lower()
    if confirm not in ["yes", "y"]:
        print("Sick leave update cancelled.")
        return

    # Remove sick employee from active rota

    for shift in affected_shifts:
        weekly_rota[day].remove(shift)

    # Find replacement for each affected shift

    for shift in affected_shifts:
        replacement_name = "No replacement"
        exception_approved = False
        print("\nREPLACEMENT REQUIRED")
        print("--------------------")
        print("Day:", day)
        print("Area:", shift["role"])
        print("Shift:", shift["shift"])
        print("Sick employee:", sick_employee["name"])

        # Find potential replacements

        candidates = []
        for employee in employees:
            if employee["id"] == sick_employee["id"]:
                continue
            if not check_availability(employee, day):
                continue
            if shift["role"] not in employee["skills"]:
                continue

            # Check opening hours

            opening, closing = opening_hours[day]
            if (
                shift["start"] < opening
                or shift["finish"] > closing
            ):
                continue

            # Check for overlapping shifts

            overlap = False
            for existing in weekly_rota[day]:
                if existing["employee_id"] == employee["id"]:
                    if (
                        shift["start"] < existing["finish"]
                        and shift["finish"] > existing["start"]
                    ):
                        overlap = True
                        break
            if overlap:
                continue

            # Calculate proposed hours

            current_hours = calculate_credited_hours(employee)
            proposed_total = current_hours + shift["hours"]
            maximum = employee["max_weekly_hours"]
            exceeds_maximum = proposed_total > maximum
            candidates.append({
                "employee": employee,
                "current_hours": current_hours,
                "proposed_total": proposed_total,
                "maximum": maximum,
                "exceeds_maximum": exceeds_maximum
            })

        # Prioritise employees within their maximum

        candidates.sort(
            key=lambda x: (
                x["exceeds_maximum"],
                x["current_hours"]
            )
        )
        print("\nPOSSIBLE REPLACEMENTS")
        if not candidates:
            print("No available trained replacements.")
        else:
            for candidate in candidates:
                employee = candidate["employee"]
                status = (
                    "EXCEEDS MAXIMUM"
                    if candidate["exceeds_maximum"]
                    else "WITHIN MAXIMUM"
                )
                print(
                    employee["id"],
                    "-",
                    employee["name"],
                    "| Current:",
                    round(candidate["current_hours"], 1),
                    "| Proposed:",
                    round(candidate["proposed_total"], 1),
                    "| Maximum:",
                    candidate["maximum"],
                    "|",
                    status
                )
        print("\nEnter employee name or ID.")
        print("Enter 0 for no replacement.")

        # Allow manager to choose another candidate

        while True:
            choice = input(
                "\nSelect replacement: "
            ).strip()
            if choice == "0":
                print("No replacement assigned.")
                break
            selected = find_employee(choice)
            if selected is None:
                print("Employee not found. Try again.")
                continue
            candidate = next(
                (
                    c for c in candidates
                    if c["employee"]["id"]== selected["id"] 
                ),
                None
            )
            if candidate is None:
                print(
                    "Employee is not eligible for this shift."
                )
                continue

            # Check maximum hours

            if candidate["exceeds_maximum"]:
                excess = (
                    candidate["proposed_total"]
                    - candidate["maximum"]
                )
                print("\nWARNING: WEEKLY MAXIMUM EXCEEDED")
                print(
                    selected["name"],
                    "would exceed the configured maximum by",
                    round(excess, 1),
                    "hours."
                )
                approval = input(
                    "Record manager exception? (yes/no): "
                ).strip().lower()
                if approval not in ["yes", "y"]:
                    print("Choose another replacement.")
                    continue
                exception_approved = True

            # Confirm replacement

            confirm = input(
                "Confirm replacement? (yes/no): "
            ).strip().lower()
            if confirm not in ["yes", "y"]:
                print("Choose another replacement.")
                exception_approved = False
                continue

            # Create replacement assignment

            if exception_approved:

                # Manager-authorised exception to
                # the application's configured maximum.
                # Availability, skills and overlap have
                # already been checked.

                replacement_assignment = shift.copy()
                replacement_assignment["employee_id"] = selected["id"]
                replacement_assignment["employee"] = selected["name"]
                replacement_assignment["primary_role"] = selected["role"]
                replacement_assignment["manager_exception"] = True
                weekly_rota[day].append(replacement_assignment)
                success = True
            else:
                success = assign_shift(
                    selected,
                    day,
                    shift["shift"],
                    shift["role"]
                )
            if success:
                replacement_name = selected["name"]
                print(
                    "\nReplacement assigned:",
                    replacement_name
                )
                break
            else:
                print(
                    "Assignment failed. Choose another employee."
                )
                exception_approved = False

        # Record sickness

        sick_records.append({
            "day": day,
            "employee": sick_employee["name"],
            "area": shift["role"],
            "shift": shift["shift"],
            "sick_hours": shift["hours"],
            "replacement": replacement_name,
            "manager_exception": exception_approved
        })
    print("\nSick leave update completed.")

# ----------------------------------------
# SICK LEAVE SUMMARY
# ----------------------------------------

def sick_leave_summary():
    if not sick_records:
        print("\nNo sick leave recorded.")
        return
    print("\nSICK LEAVE SUMMARY")
    print("==================")
    for record in sick_records:
        print(
            record["day"],
            "| Sick Employee:",
            record["employee"],
            "| Area:",
            record["area"],
            "| Sick Hours:",
            record["sick_hours"],
            "| Replacement:",
            record["replacement"],
            "| Manager Exception:",
            "Yes" if record["manager_exception"] else "No"
        )

# ----------------------------------------
# RUN APPLICATION
# ----------------------------------------

if __name__ == "__main__":
    # Generate rota
    generate_weekly_rota()

    # Display initial results
    display_rota()
    employee_hours_summary()
    check_daily_coverage()

    # Manager sick leave update
    manager_sick_leave_update()

    # Display updated results if sickness recorded
    if sick_records:
        print("\nUPDATED ROTA AFTER SICK LEAVE")
        display_rota()
        employee_hours_summary()
        check_daily_coverage()

    # Always display sickness summary
    sick_leave_summary()