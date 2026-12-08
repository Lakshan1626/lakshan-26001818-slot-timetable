# Experiment 04 — Slot Timetable

## Aim

Create a Django project with a view and HTML template that displays a weekly slot timetable.

## Best matching reference

This implementation follows the Django project/app and static HTML table approach in [selvasachein/slot](https://github.com/selvasachein/slot). Its README outlines a Django app, a timetable page, and HTML table rows for slot entries. The other listed references contain similar short lab notes but no project source at the repository root.

## Features

- Responsive Monday–Friday schedule with eight class slots and a lunch break.
- Course, faculty, room, and time displayed for each slot.
- Day filters and a print-friendly layout.
- Illustrative sample schedule; replace it with your actual course slots.

## Run locally

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py runserver
```

Open http://127.0.0.1:8000/ to view the timetable.

## Note

The timetable entries are sample content, not a personal or official class schedule. This repository includes a design preview mockup, not evidence captured from a live application.

Preview: `mockups/weekly-timetable-preview.svg`.

## Repository

URL: https://github.com/Lakshan1626/lakshan-26001818-slot-timetable
