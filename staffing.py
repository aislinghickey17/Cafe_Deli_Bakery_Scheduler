# Minimum staffing requirements

staffing_requirements = {
    "Kitchen": 1,
    "Deli/Bakery": 1,
    "Front of House": 1,
    "Washing/Cleaning": 1
}

# Lunchtime staffing requirements

lunch_staffing = {
    "Kitchen": 2,
    "Deli/Bakery": 2,
    "Front of House": 2,
    "Washing/Cleaning": 1
}

# Define busy lunchtime period

lunch_start = "12:00"
lunch_end = "14:00"

# Only run the following code when staffing.py
# is executed directly

if __name__ == "__main__":

    # Display normal staffing requirements

    print("Normal Staffing Requirements:")
    for area, staff in staffing_requirements.items():
        print(area, ":", staff, "employees")

    # Display lunchtime staffing requirements

    print("\nLunchtime Staffing Requirements:")
    for area, staff in lunch_staffing.items():
        print(area, ":", staff, "employees")

    # Calculate total staffing requirements

    normal_total = sum(staffing_requirements.values())
    lunch_total = sum(lunch_staffing.values())

    print("\nTotal Staffing Requirements:")
    print("Normal Hours:", normal_total, "employees")
    print("Lunchtime:", lunch_total, "employees")

    # Display lunchtime period

    print("\nBusy Lunchtime Period:")
    print("Start:", lunch_start)
    print("Finish:", lunch_end)