def calculate_energy_expended(activity_type, duration_minutes, intensity):
    if activity_type == "running":
        if intensity == "low":
            rate = 10
        elif intensity == "medium":
            rate = 14
        elif intensity == "high":
            rate = 18
    elif activity_type == "cycling":
        if intensity == "low":
            rate = 7
        elif intensity == "medium":
            rate = 11
        elif intensity == "high":
            rate = 15
    elif activity_type == "swimming":
        if intensity == "low":
            rate = 9
        elif intensity == "medium":
            rate = 13
        elif intensity == "high":
            rate = 17
    else:
        return "Invalid activity type"
    
    total_energy = rate * duration_minutes
    return total_energy

def calculate_performance_intensity(age, baseline_hr, training_hr):
    max_hr = 220 - age
    heart_rate_reserve = max_hr - baseline_hr
    intensity_percent = (training_hr - baseline_hr) / heart_rate_reserve * 100
    return intensity_percent


def determine_effort_level(intensity_percent):
    if intensity_percent < 50:
        return "Recovery Level"
    elif intensity_percent < 60:
        return "Endurance Level"
    elif intensity_percent < 70:
        return "Aerobic Level"
    elif intensity_percent < 85:
        return "Threshold Level"
    else:
        return "Peak Power Level"

def calculate_training_points(energy, duration, level_bonus):
    base_points = energy * 0.1 + duration * 2
    if level_bonus == "Recovery Level":
        multiplier = 0.5
    elif level_bonus == "Endurance Level":
        multiplier = 1.0
    elif level_bonus == "Aerobic Level":
        multiplier = 1.2
    elif level_bonus == "Threshold Level":
        multiplier = 1.5
    elif level_bonus == "Peak Power Level":
        multiplier = 1.8
    else:
        return "Invalid effort level"
    
    final_points = base_points * multiplier
    return round(final_points, 1)


def requires_recovery(training_days, total_minutes, avg_intensity):
    if training_days >= 6:
        return True
    elif total_minutes > 450 and avg_intensity > 70:
        return True
    elif training_days >= 4 and avg_intensity > 80:
        return True
    else:
        return False

def generate_training_summary(athlete, activity_type, duration, intensity, age, baseline_hr, training_hr, training_days):
    energy = calculate_energy_expended(activity_type, duration, intensity)
    intensity_percent = calculate_performance_intensity(age, baseline_hr, training_hr)
    effort_level = determine_effort_level(intensity_percent)
    training_points = calculate_training_points(energy, duration, effort_level)
    rest_needed = requires_recovery(training_days, duration, intensity_percent)

    print("========================================")
    print(f"Training Summary for: {athlete}")
    print("----------------------------------------")
    print(f"Activity Type: {activity_type}")
    print(f"Duration: {duration} minutes")
    print(f"Intensity Level: {intensity}")
    print(f"Energy Expended: {energy}")
    print("Performance Analysis:")
    print(f"   Age: {age}, Baseline HR: {baseline_hr}, Training HR: {training_hr}")
    print(f"   Intensity: {intensity_percent:.1f}%")
    print(f"   Effort Level: {effort_level}")
    print(f"Training Points: {training_points}")
    print(f"Consecutive Training Days: {training_days}")
    print(f"Recovery Day Required: {'Yes' if rest_needed else 'No'}\n")



print("\nSPORTS TRAINING ANALYZER")
print()
generate_training_summary("Sam", "running", 45, "high", 28, 65, 155, 3)
generate_training_summary("Morgan", "cycling", 60, "medium", 35, 70, 140, 5)
generate_training_summary("Taylor", "swimming", 30, "low", 42, 68, 95, 7)