This repository contains a deliberately insecure Flask web application and a simple Dockerfile to demonstrate WizCode's code and Docker vulnerability detection features.


**IMPORTANT - Safety & Usage**
- Only run this project in an isolated local environment (e.g., a disposable virtual machine or container) that is NOT reachable from the public internet.
- Do NOT deploy this code to production or to any network you care about.
- The code intentionally contains common vulnerabilities for demonstration purposes. Do NOT attempt to exploit remote systems — use only for authorized testing in a controlled lab.


Files included:
- app.py (Flask application with multiple insecure endpoints)
- templates/index.html (simple template demonstrating reflected XSS)
- requirements.txt (Python dependencies)
- Dockerfile (insecure Dockerfile for demo)
- run_demo.sh (helper script to build/run container locally)