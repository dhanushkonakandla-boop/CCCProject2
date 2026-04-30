def greedy_coloring(subjects, conflicts):
    schedule = {}
    
    for subject in subjects:
        used_slots = set()
        
        for neighbor in conflicts[subject]:
            if neighbor in schedule:
                used_slots.add(schedule[neighbor])
        
        slot = 1
        while slot in used_slots:
            slot += 1
        
        schedule[subject] = slot
    
    return schedule