
LATE_TIME = 24 #time before submission capped for lateness
LATE_CAP = 40 #maximum mark if submitted late 

def get_grade(mark): #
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

def late_submission_cap(mark, hours_late): #limits the maximum mark if submitted late 
    if hours_late > LATE_TIME:
        return min(mark, LATE_CAP) #return the smallest item
    return mark

