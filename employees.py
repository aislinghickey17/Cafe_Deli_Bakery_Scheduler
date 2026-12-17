# CAFE / DELI / BAKERY EMPLOYEE DATABASE

# All work areas

all_skills = [
    "Kitchen",
    "Deli/Bakery",
    "Front of House",
    "Washing/Cleaning"
]

# Days of the week

all_days = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]
weekend_days = [
    "Saturday",
    "Sunday"
]
# Employee information

employees = [
    {
        "id": 1,
        "name": "Emma",
        "role": "Kitchen",
        "skills": all_skills.copy(),
        "employment_type": "Full-time",
        "weekly_hours": 38,
        "max_weekly_hours": 40,
        "available_days": all_days.copy(),
        "unavailable_days": ["Wednesday"],
        "absence_reason": "Annual Leave"
    },
    {
        "id": 2,
        "name": "Jack",
        "role": "Deli/Bakery",
        "skills": all_skills.copy(),
        "employment_type": "Part-time",
        "weekly_hours": 20,
        "max_weekly_hours": 30,
        "available_days": all_days.copy(),
        "unavailable_days": [],
        "absence_reason": None
    },
    {
        "id": 3,
        "name": "Sarah",
        "role": "Front of House",
        "skills": [
            "Front of House",
            "Deli/Bakery"
        ],
        "employment_type": "Weekend",
        "weekly_hours": 8,
        "max_weekly_hours": 16,
        "available_days": weekend_days.copy(),
        "unavailable_days": [],
        "absence_reason": None
    },
    {
        "id": 4,
        "name": "Michael",
        "role": "Kitchen",
        "skills": all_skills.copy(),
        "employment_type": "Part-time",
        "weekly_hours": 20,
        "max_weekly_hours": 30,
        "available_days": all_days.copy(),
        "unavailable_days": [],
        "absence_reason": None
    },
    {
        "id": 5,
        "name": "Aoife",
        "role": "Deli/Bakery",
        "skills": all_skills.copy(),
        "employment_type": "Full-time",
        "weekly_hours": 38,
        "max_weekly_hours": 40,
        "available_days": all_days.copy(),
        "unavailable_days": [],
        "absence_reason": None
    },
    {
        "id": 6,
        "name": "Daniel",
        "role": "Front of House",
        "skills": all_skills.copy(),
        "employment_type": "Full-time",
        "weekly_hours": 38,
        "max_weekly_hours": 40,
        "available_days": all_days.copy(),
        "unavailable_days": [],
        "absence_reason": None
    },
    {
        "id": 7,
        "name": "Chloe",
        "role": "Washing/Cleaning",
        "skills": all_skills.copy(),
        "employment_type": "Part-time",
        "weekly_hours": 20,
        "max_weekly_hours": 30,
        "available_days": all_days.copy(),
        "unavailable_days": [],
        "absence_reason": None
    },
    {
        "id": 8,
        "name": "Liam",
        "role": "Kitchen",
        "skills": all_skills.copy(),
        "employment_type": "Part-time",
        "weekly_hours": 20,
        "max_weekly_hours": 30,
        "available_days": [
            "Monday",
            "Wednesday",
            "Thursday",
            "Friday",
            "Saturday",
            "Sunday"
        ],
        "unavailable_days": [],
        "absence_reason": None
    },
    {
        "id": 9,
        "name": "Sophie",
        "role": "Front of House",
        "skills": all_skills.copy(),
        "employment_type": "Part-time",
        "weekly_hours": 20,
        "max_weekly_hours": 30,
        "available_days": [
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday",
            "Saturday",
            "Sunday"
        ],
        "unavailable_days": [],
        "absence_reason": None
    },
    {
        "id": 10,
        "name": "Ryan",
        "role": "Deli/Bakery",
        "skills": [
            "Deli/Bakery",
            "Front of House"
        ],
        "employment_type": "Weekend",
        "weekly_hours": 8,
        "max_weekly_hours": 16,
        "available_days": weekend_days.copy(),
        "unavailable_days": [],
        "absence_reason": None
    },
    {
        "id": 11,
        "name": "Katie",
        "role": "Washing/Cleaning",
        "skills": [
            "Washing/Cleaning",
            "Front of House"
        ],
        "employment_type": "Weekend",
        "weekly_hours": 8,
        "max_weekly_hours": 16,
        "available_days": weekend_days.copy(),
        "unavailable_days": [],
        "absence_reason": None
    },
    {
        "id": 12,
        "name": "Ben",
        "role": "Front of House",
        "skills": all_skills.copy(),
        "employment_type": "Part-time",
        "weekly_hours": 20,
        "max_weekly_hours": 30,
        "available_days": all_days.copy(),
        "unavailable_days": [],
        "absence_reason": None
    }
]
# Display employee information

if __name__ == "__main__":
    print("CAFE / DELI / BAKERY EMPLOYEE LIST")
    print("---------------------------------")
    for employee in employees:
        print(
            employee["id"],
            "-",
            employee["name"],
            "-",
            employee["employment_type"],
            "- Target:",
            employee["weekly_hours"],
            "- Maximum:",
            employee["max_weekly_hours"]
        )
    print("\nTotal Employees:", len(employees))
    total_hours = sum(
        employee["weekly_hours"]
        for employee in employees
    )
    print("Total Weekly Target Hours:", total_hours)