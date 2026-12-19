DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

TIME_SLOTS = ["09:00-10:00", "10:00-11:00", "11:00-12:00", "13:00-14:00"]

ALL_SLOTS = [(day, time) for day in DAYS for time in TIME_SLOTS]


DEPARTMENTS = {
    "CS": [
        {"subject": "Programming", "teacher": "Ahmed", "sessions": 2},
        {"subject": "Mathematics", "teacher": "Sara", "sessions": 2},
        {"subject": "AI Fundamentals", "teacher": "Usman", "sessions": 2},
    ],
    "SE": [
        {"subject": "Programming", "teacher": "Ahmed", "sessions": 2},
        {"subject": "Database", "teacher": "Hina", "sessions": 2},
        {"subject": "Mathematics", "teacher": "Sara", "sessions": 2},
    ],
    "AI": [
        {"subject": "Python", "teacher": "Usman", "sessions": 2},
        {"subject": "Database", "teacher": "Hina", "sessions": 2},
        {"subject": "Statistics", "teacher": "Bilal", "sessions": 2},
    ],
}

TEACHER_AVAILABILITY = {
    teacher: set(ALL_SLOTS)
    for teacher in ["Ahmed", "Sara", "Usman", "Hina", "Bilal"]
}

TEACHER_AVAILABILITY["Bilal"] = {s for s in ALL_SLOTS if s[1] != "09:00-10:00"}