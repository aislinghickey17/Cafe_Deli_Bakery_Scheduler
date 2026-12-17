# Import datetime for calculating shift durations

from datetime import datetime

# Cafe opening hours

opening_hours = {
    "Monday": ("07:00", "18:00"),
    "Tuesday": ("07:00", "18:00"),
    "Wednesday": ("07:00", "18:00"),
    "Thursday": ("07:00", "18:00"),
    "Friday": ("07:00", "18:00"),
    "Saturday": ("08:00", "17:00"),
    "Sunday": ("08:00", "17:00")
}

# Available shift patterns

shift_patterns = {
    "Morning": ("07:00", "13:00"),
    "Afternoon": ("12:00", "18:00"),
    "Full Day": ("07:00", "16:00"),
    "Mid": ("09:00", "15:00"),
    "Weekend Morning": ("08:00", "14:00"),
    "Weekend Afternoon": ("11:00", "17:00"),
    "Weekend Full Day": ("08:00", "16:00"),
    "Lunch Cover": ("11:00", "15:00")
}

# Only display information when shifts.py runs directly

if __name__ == "__main__":
    print("CAFE OPENING HOURS")
    print("------------------")

    for day, hours in opening_hours.items():
        print(day, ":", hours[0], "-", hours[1])
    print("\nAVAILABLE SHIFT PATTERNS")
    for shift, times in shift_patterns.items():
        print(shift, ":", times[0], "-", times[1])
    print("\nSHIFT DURATIONS")

    for shift, times in shift_patterns.items():
        start = datetime.strptime(times[0], "%H:%M")
        finish = datetime.strptime(times[1], "%H:%M")
        duration = finish - start
        hours = duration.total_seconds() / 3600
        print(shift, ":", hours, "hours")