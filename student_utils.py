def get_grade(avg, pass_mark=40):
    if avg >= 90:
        return 'A'
    elif avg >= 80:
        return 'B'
    elif avg >= 70:
        return 'C'
    elif avg >= pass_mark:
        return 'D'
    else:
        return 'F'
    

def calculate_average(*marks):
    if not marks:
        return 0
    total = sum(marks)
    return total / len(marks)
