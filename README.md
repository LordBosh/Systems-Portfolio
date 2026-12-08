# Joshua Bene | Engineering Systems Portfolio

Hands-on software projects focused on aerospace workflows, systems integration, test engineering, configuration management, networking, and homelab operations. Each project combines a Python/Flask backend with a responsive browser interface and automated tests.

> All aircraft, equipment, maintenance, and program records in this repository are fictional. No employer, customer, military, controlled, or proprietary data is included.

## Featured projects

### Engineering Change and Configuration Tracker

![Engineering Change Tracker](screenshots/engineering-change-tracker.png)

Configuration-control application for controlled items, engineering change requests, approval states, and audit history.

**Demonstrates:** Python, Flask, SQLite, REST APIs, workflow validation, audit trails, configuration management, automated testing.

[Source code](engineering-change-tracker) · [Live demo](https://joshua-change-control.onrender.com)

### Aircraft Discrepancy Tracker

![Aircraft Discrepancy Tracker](screenshots/aircraft-discrepancy-tracker.png)

Maintenance workflow application for recording aircraft discrepancies, assigning ownership, documenting corrective action, verifying repairs, and closing records.

**Demonstrates:** aerospace maintenance concepts, systems integration, test evidence, Python, Flask, SQLite, lifecycle workflows.

[Source code](aircraft-discrepancy-tracker) · [Live demo](https://joshua-aircraft-discrepancy.onrender.com)

### Network Design and Troubleshooting Lab

![Network Troubleshooting Lab](screenshots/network-troubleshooting-lab.png)

Interactive incident simulator covering TCP/IP, addressing, switching, routing, DHCP, DNS, Wi-Fi, and structured root-cause analysis.

**Demonstrates:** network troubleshooting, diagnostic reasoning, VLANs, routers and switches, Python APIs, automated subnet tests.

[Source code](network-design-troubleshooting-lab) · [Live demo](https://joshua-network-lab.onrender.com)

### NostalgiaBox

![NostalgiaBox](screenshots/nostalgiabox.png)

Personal media scheduling application that catalogs local content and creates rating-aware, television-style channel guides.

**Demonstrates:** product design, media metadata, scheduling logic, parental controls, Flask, SQLite, responsive UI design.

[Source code](nostalgiabox) · [Live demo](https://joshua-nostalgiabox.onrender.com)

### Homelab Network and Software Deployment

![Homelab Health Dashboard](screenshots/homelab-health-dashboard.png)

Service-health dashboard for checking web endpoints, reporting availability, recording latency, and presenting operational status.

**Demonstrates:** homelab operations, HTTP monitoring, deployment, observability, service health, automated testing.

[Source code](homelab-deployment) · [Live demo](https://joshua-homelab-monitor.onrender.com)

## Technical skills represented

- **Languages and data:** Python, JavaScript, HTML, CSS, SQL, SQLite
- **Backend:** Flask, REST APIs, Gunicorn, validation, audit logging
- **Engineering:** systems integration, verification, discrepancy control, configuration management
- **Networking:** TCP/IP, VLANs, DHCP, DNS, routing, switching, Wi-Fi troubleshooting, monitoring
- **Development:** Git, GitHub, CI workflows, unit testing, responsive interface design

## Run a project locally

```bash
cd engineering-change-tracker
python -m pip install -r requirements.txt
python seed_demo.py
python app.py
```

Open `http://127.0.0.1:5000`. Each project README contains its specific test and startup commands.

## Testing

The repository includes 13 automated tests across the five projects. From an individual project directory, run:

```bash
python -m unittest discover -s tests -v
```

## Data policy

- No employer, Gulfstream, customer, military, controlled, or proprietary information.
- No copyrighted television episodes or commercial media.
- All example identifiers, aircraft, test results, and maintenance records are fictional.
- Passwords and secrets must remain in ignored environment files and never be committed.

