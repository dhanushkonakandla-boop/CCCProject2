def print_schedule(schedule):
    print("\n📅 Exam Timetable:")
    for subject, slot in schedule.items():
        print(f"{subject} → Day {slot}")