STUDENTS = {
    "S101": {
        "name": "Yatharth",
        "maths": 91,
        "physics": 95,
        "chemistry": 90
    },
    "S102": {
        "name": "Deep",
        "maths": 99,
        "physics": 80,
        "chemistry": 70,
    },
    "S103": {
        "name": "Prit",
        "maths": 75,
        "physics": 80,
        "chemistry": 83
    },
    "S104": {
        "name": "Brijesh",
        "maths": 70,
        "physics": 75,
        "chemistry": 94
    }
}

def get_student_result(name: str):
    """
    Returns student marks
    """

    for student in STUDENTS.values():
        if student["name"].lower() == name.lower():
            return student

    return {
        "error": f"Student '{name}' not found"
    }


def calculate_percentage(
    maths: int,
    physics: int,
    chemistry: int
):
    """
    Calculate percentage
    """

    total = maths + physics + chemistry

    percentage = round(
        (total / 300) * 100,
        2
    )

    return {
        "percentage": percentage
    }


def get_grade(percentage: float):

    if percentage >= 90:
        return "A+"

    if percentage >= 80:
        return "A"

    if percentage >= 70:
        return "B"

    if percentage >= 60:
        return "C"

    return "D"


def get_topper():

    topper = None

    highest_percentage = 0

    for student in STUDENTS.values():

        percentage = round(
            (
                student["maths"]
                + student["physics"]
                + student["chemistry"]
            ) / 300 * 100,
            2
        )

        if percentage > highest_percentage:

            highest_percentage = percentage

            topper = {
                "name": student["name"],
                "percentage": percentage,
                "grade": get_grade(
                    percentage
                )
            }

    return topper
