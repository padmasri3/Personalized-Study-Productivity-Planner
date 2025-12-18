from app.utils import validate_time, get_motivation_message, format_duration

def parse_subjects(subjects_input):
    """
    Parse subjects input string into a list of tuples:
    [('Math', 'High'), ('Physics', 'Medium')]
    """
    subjects_list = []
    items = subjects_input.split(",")
    for item in items:
        if ":" in item:
            name, priority = item.split(":")
            subjects_list.append((name.strip(), priority.strip().capitalize()))
    return subjects_list

def pick_subject(subjects_list, energy):
    """
    Pick the subject to start with based on energy:
    High → High priority, Medium → Medium, Low → Low or easiest
    """
    priority_order = {"High": 3, "Medium": 2, "Low": 1}
    # Sort subjects by priority number descending
    subjects_list.sort(key=lambda x: priority_order.get(x[1], 1), reverse=True)

    # Decide which subject to start with based on energy
    if energy == "High":
        for s, p in subjects_list:
            if p == "High":
                return s
    elif energy == "Medium":
        for s, p in subjects_list:
            if p == "Medium":
                return s
    else:  # Low energy
        for s, p in subjects_list[::-1]:
            if p == "Low":
                return s
    # Fallback: first subject
    return subjects_list[0][0] if subjects_list else "No Subject"
def generate_study_plan(subjects_input, time_available, energy, mood):
    time_minutes = validate_time(time_available)
    if time_minutes is None:
        return "Please enter a valid number for available time (in hours)."

    subjects_list = parse_subjects(subjects_input)
    first_subject = pick_subject(subjects_list, energy)

    # Rule-based logic for intensity
    if energy == "High" and mood == "Relaxed":
        intensity = "Difficult topics"
        duration = int(time_minutes * 0.9)
        break_msg = get_break_suggestion(duration)

    elif energy == "Medium" and mood == "Relaxed":
        intensity = "Moderate topics"
        duration = int(time_minutes * 0.65)
        break_msg = get_break_suggestion(duration)

    elif energy == "Low" or mood == "Stressed":
        intensity = "Light revision"
        duration = int(time_minutes * 0.4)
        break_msg = get_break_suggestion(duration)

    else:
        intensity = "Moderate topics"
        duration = int(time_minutes * 0.5)
        break_msg = get_break_suggestion(duration)


    motivation = get_motivation_message(energy, mood)
    duration_formatted = format_duration(duration)

    output_text = (
        f"Suggested Subject to Start: {first_subject}\n"
        f"Study Focus: {intensity}\n"
        f"Recommended Duration: {duration_formatted}\n"
        f"Break Suggestion: {break_msg}\n"
        f"Motivation: {motivation}"
    )
    return output_text
def get_break_suggestion(duration_minutes):
    """
    Suggest break based on study duration
    """
    if duration_minutes < 60:
        return "Optional short break"
    elif 60 <= duration_minutes <= 120:
        return "Take a 5–10 minute break"
    else:
        return "Take a 10–15 minute break"
