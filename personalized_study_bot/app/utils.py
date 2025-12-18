# Validate time input (in hours)
def validate_time(time_input):
    try:
        hours = float(time_input)
        if hours <= 0:
            return None
        return int(hours * 60)  # Convert hours to minutes
    except ValueError:
        return None

# Format duration in hours and minutes
def format_duration(minutes):
    hrs = minutes // 60
    mins = minutes % 60
    if hrs > 0:
        return f"{hrs} hr {mins} min" if mins > 0 else f"{hrs} hr"
    else:
        return f"{mins} min"

# Motivational messages remain the same
def get_motivation_message(energy, mood):
    if energy == "High" and mood == "Relaxed":
        return "You’re ready to conquer tough topics today!"
    elif energy == "Medium" and mood == "Relaxed":
        return "Steady progress is better than none. Keep going!"
    elif energy == "Low" or mood == "Stressed":
        return "Take it easy and focus on light revisions. You’ve got this!"
    else:
        return "Stay focused and make the most of your study time!"
