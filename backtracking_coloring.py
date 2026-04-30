def is_safe(subject, slot, schedule, conflicts):
    for neighbor in conflicts[subject]:
        if neighbor in schedule and schedule[neighbor] == slot:
            return False
    return True


def backtracking(subjects, conflicts, schedule, index, max_slots):
    if index == len(subjects):
        return True

    subject = subjects[index]

    for slot in range(1, max_slots + 1):
        if is_safe(subject, slot, schedule, conflicts):
            schedule[subject] = slot

            if backtracking(subjects, conflicts, schedule, index + 1, max_slots):
                return True

            del schedule[subject]

    return False


def solve_backtracking(subjects, conflicts):
    for max_slots in range(1, len(subjects) + 1):
        schedule = {}
        if backtracking(subjects, conflicts, schedule, 0, max_slots):
            return schedule
    return None