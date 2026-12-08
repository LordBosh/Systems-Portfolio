# Aircraft Discrepancy Tracker

A fictional aircraft discrepancy lifecycle application built with Python and SQLite. It demonstrates structured troubleshooting records without using employer or customer information.

## Browser demo

Run `python -m pip install -r requirements.txt`, then `python app.py`, and open `http://127.0.0.1:5001`. The dashboard creates and updates live SQLite records.

## Workflow

`Open -> In Work -> Awaiting Test -> Closed`

A discrepancy can also be placed `On Hold`. Closing requires both corrective action and verification results.

## Run

```bash
python discrepancy_tracker.py --db demo.db init
python discrepancy_tracker.py --db demo.db open TRAINER-01 AVIONICS "Display intermittently blanks" jbene
python discrepancy_tracker.py --db demo.db list
python -m unittest discover -s tests -v
```

Run `python seed_demo.py` to create a disposable fictional training fleet.

## Portfolio value

Shows SQL schema design, input validation, lifecycle rules, audit-friendly timestamps, CLI design, and aviation-domain translation.

