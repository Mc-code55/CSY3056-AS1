def get_grade(mark):
    if mark >= 70:
        return "First"
    elif mark >= 60:
        return "2-1"
    elif mark >= 50:
        return "2-2"
    elif mark >= 40:
        return "Third"
    else:
        return "Fail"
