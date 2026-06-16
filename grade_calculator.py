def calculate_grade(score):
    if isinstance(score, bool) or not isinstance(score, (int, float)):
        raise TypeError("score must be an int or float")
    if score < 0 or score > 100:
        raise ValueError("score must be between 0 and 100")

    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"
