from employees import employees
 

# Check employee availability

def check_availability(employee, day):

    if day not in employee["available_days"]:
        return False

    if day in employee["unavailable_days"]:
        return False
    return True

 

# Test availability for Wednesday

if __name__ == "__main__":
    day = "Wednesday"

    print("Employee Availability for", day)

    for employee in employees:
        if check_availability(employee, day):
            print(employee["name"], "- Available")
        else:
            print(employee["name"], "- Unavailable")
