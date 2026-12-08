# Run an interactive dashboard on Windows

1. Extract the ZIP; do not run files from inside it.
2. In VS Code use **File > Open Folder** and select one project folder.
3. Open **Terminal > New Terminal**.
4. Install its dependency once:

```powershell
python -m pip install -r requirements.txt
```

5. Start the web server:

```powershell
python app.py
```

6. Open the printed local address in a browser.

| Project | Address |
|---|---|
| Engineering Change Tracker | http://127.0.0.1:5000 |
| Aircraft Discrepancy Tracker | http://127.0.0.1:5001 |
| NostalgiaBox | http://127.0.0.1:5002 |
| Network Troubleshooting Lab | http://127.0.0.1:5003 |
| Homelab Dashboard | http://127.0.0.1:5004 |

Stop a server with `Ctrl+C` in its terminal. Run only one project per terminal. The static HTML files now expect their Flask server, so opening `demo/index.html` directly will not load live data.
