# Network Design and Troubleshooting Lab

A documented small engineering-company network segmented into Administration, Engineering, Test Lab, Guest, and Management VLANs. The lab can be recreated in Cisco Packet Tracer, GNS3, or physical equipment.

## Browser demo

Run `python -m pip install -r requirements.txt`, then `python app.py`, and open `http://127.0.0.1:5003` for the interactive fault-diagnosis simulator.

## Design goals

- Isolate guest devices from business systems.
- Give the test lab controlled access to engineering services.
- Use DHCP for client networks and static addressing for infrastructure.
- Document a repeatable troubleshooting method.
- Avoid presenting simulated experience as production administration.

## Addressing plan

| VLAN | Name | Subnet | Gateway | Use |
|---:|---|---|---|---|
| 10 | ADMIN | 10.20.10.0/24 | 10.20.10.1 | Administrative clients |
| 20 | ENGINEERING | 10.20.20.0/24 | 10.20.20.1 | Engineering workstations |
| 30 | TEST-LAB | 10.20.30.0/24 | 10.20.30.1 | Test equipment and lab clients |
| 40 | GUEST | 10.20.40.0/24 | 10.20.40.1 | Internet-only wireless clients |
| 99 | MANAGEMENT | 10.20.99.0/24 | 10.20.99.1 | Switch/AP management |

## Repository contents

- `docs/topology.md` - logical topology and traffic rules
- `configs/core-switch.example.txt` - example IOS-style lab configuration
- `docs/incidents.md` - five fault scenarios and resolution notes
- `tests/test_addressing.py` - validates that the documented subnets do not overlap

## Run the documentation test

```bash
python -m unittest discover -s tests -v
```

## Interview discussion

Explain why the guest VLAN is isolated, how DHCP reaches each subnet, how you would identify a Layer 1 versus Layer 3 failure, and why diagrams/configuration backups matter.

