def read_number(message, minimum=0, maximum=20):
    """Ask the user for a number between minimum and maximum."""
    while True:
        try:
            value = float(input(message))
            if minimum <= value <= maximum:
                return value
            print(f"Please enter a number between {minimum} and {maximum}.")
        except ValueError:
            print("Invalid number, try again.")


def get_appreciation(average):
    """Return a text appreciation based on the average."""
    if average >= 16:
        return "Excellent"
    if average >= 14:
        return "Very good"
    if average >= 12:
        return "Good"
    if average >= 10:
        return "Pass"
    return "Fail"