# Athlete Injury Tracker & Recovery Manager

A Django web app that helps physiotherapists and sports medicine practitioners manage athlete injuries and rehabilitation. It records injuries, builds rehab plans, logs treatment sessions and shows each athlete's recovery progress over time.

Exercises for rehab plans come from the [Wger Workout Manager](https://wger.de/) REST API, so practitioners choose from a real exercise database instead of typing exercises in by hand.

Built as a university project (Programming II) and later given a new user interface.

![Dashboard](docs/dash.png)

## Features
- **Athlete management**: register athletes with personal info, sport and contact details.
- **Injury logging**: record injury type, body part, severity (grade 1 to 5), date and notes.
- **Rehab plan builder**: create a plan for an injury, with exercises fetched from the Wger API for that body part.
- **Treatment session log**: log each session with pain score (0 to 10), duration and notes.
- **Dashboard**: all active rehab plans with latest pain score, and a "Ready to return" flag when pain reaches 0.
- **Recovery progress**: line chart of pain score over time (Chart.js) and full session history.

| Athletes | Rehab plan |
|---|---|
| ![Athletes](docs/list.png) | ![Rehab plan](docs/plan.png) |

## Tech stack
Python, Django, SQLite, Wger REST API (`requests`), Chart.js, pytest + pytest-django.

## Setup
```bash
git clone https://github.com/talldiana/athlete-injury-tracker.git
cd athlete-injury-tracker
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Then open http://127.0.0.1:8000.

## Tests
```bash
pytest tracker/tests/ -v
```

## How to use
1. **Add an athlete**: click *+ Add athlete* and fill in name, age, sport and email.
2. **Log an injury**: on the Athletes page, click *Log injury* on an athlete's card. Range of motion and muscle strength have no separate fields, because how they are measured depends on the patient and body part; they go in the notes instead.
3. **Create a rehab plan**: click *Create rehab plan* next to an injury. This also loads matching exercises from the Wger API.
4. **Add exercises**: on the rehab plan page, pick an exercise and set sets, reps and times per week.
5. **Log a session**: click *Log session* and enter pain score, duration and notes.
6. **Track progress**: click *View progress* to see the pain score chart and session history, or open the *Dashboard* for an overview of all active plans.

## Note
`settings.py` uses Django's development defaults (`DEBUG = True`, a development secret key). It is meant to run locally, not in production.
