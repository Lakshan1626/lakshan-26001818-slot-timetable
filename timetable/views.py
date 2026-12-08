from django.shortcuts import render

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
SLOTS = [
    {"time": "08:00 – 08:50", "label": "SLOT 01"},
    {"time": "08:50 – 09:40", "label": "SLOT 02"},
    {"time": "09:50 – 10:40", "label": "SLOT 03"},
    {"time": "10:40 – 11:30", "label": "SLOT 04"},
    {"time": "11:30 – 12:20", "label": "SLOT 05"},
    {"time": "13:10 – 14:00", "label": "SLOT 06"},
    {"time": "14:00 – 14:50", "label": "SLOT 07"},
    {"time": "14:50 – 15:40", "label": "SLOT 08"},
]

# Illustrative sample schedule; replace these courses, faculty, and rooms with your own.
COURSES = [
    ["Web Application Development", "Discrete Mathematics", "Data Structures", "Web Application Development", "Database Systems"],
    ["Database Systems", "Operating Systems", "Computer Networks", "Discrete Mathematics", "Operating Systems"],
    ["Data Structures", "Web Application Development", "Database Systems", "Computer Networks", "Discrete Mathematics"],
    ["Computer Networks", "Data Structures", "Operating Systems", "Database Systems", "Web Application Development"],
    ["Discrete Mathematics", "Computer Networks", "Web Application Development", "Data Structures", "Computer Networks"],
    ["Operating Systems", "Database Systems", "Discrete Mathematics", "Operating Systems", "Data Structures"],
    ["Project Studio", "Project Studio", "Professional Skills", "Project Studio", "Professional Skills"],
    ["Library / Study", "Tutorial", "Library / Study", "Tutorial", "Library / Study"],
]
FACULTY = ["Dr. Meera", "Prof. Anand", "Dr. Kavi", "Prof. Ravi", "Dr. Nila"]
ROOMS = ["B-204", "A-108", "C-301", "B-105", "A-206"]

def timetable_home(request):
    selected_day = request.GET.get("day", "All")
    if selected_day not in DAYS:
        selected_day = "All"
    day_indexes = list(range(len(DAYS))) if selected_day == "All" else [DAYS.index(selected_day)]
    schedule = []
    for slot_index, slot in enumerate(SLOTS):
        cells = []
        for day_index in day_indexes:
            subject = COURSES[slot_index][day_index]
            cells.append({
                "day": DAYS[day_index], "subject": subject,
                "faculty": FACULTY[(slot_index + day_index) % len(FACULTY)],
                "room": ROOMS[(slot_index * 2 + day_index) % len(ROOMS)],
                "kind": "break" if subject in ("Library / Study", "Tutorial") else "class",
            })
        schedule.append({**slot, "cells": cells})
    return render(request, "timetable/home.html", {
        "days": DAYS, "schedule": schedule, "selected_day": selected_day,
        "visible_days": [DAYS[i] for i in day_indexes],
    })
