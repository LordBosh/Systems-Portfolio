# Engineering Change and Configuration Tracker

A Python/SQLite command-line application demonstrating configuration identification, controlled change states, approval records, revision history, and auditability.

## Browser demo

Run the live dashboard:
```bash
python -m pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000`. The forms and workflow buttons write to SQLite.

## Features

- Register configuration-controlled items.
- Submit an engineering change request (ECR).
- Move a change through Draft, Review, Approved, Implemented, or Rejected states.
- Record every state transition in an immutable audit table.
- Produce a configuration status report.

## Run

```bash
python change_tracker.py --db demo.db init
python change_tracker.py --db demo.db add-item HARNESS-100 A "Fictional test harness"
python change_tracker.py --db demo.db create-change HARNESS-100 "Update connector callout" jbene
python change_tracker.py --db demo.db report
python -m unittest discover -s tests -v
```

Run `python seed_demo.py` to create a disposable fictional database for demonstrations.

This project uses fictional data and is not a substitute for an approved aerospace configuration-management system.

