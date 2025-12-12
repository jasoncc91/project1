# removed the minus portion off of  the def grades to make it more traditional
def grades(points: int) -> str:
    """Calculates  grades based on the highest test score"""
    if points >= 90:
        return 'A'
    elif points >= 80:
        return 'B'
    elif points >= 70:
        return 'C'
    elif points >= 60:
        return 'D'
    else:
        return 'F'

