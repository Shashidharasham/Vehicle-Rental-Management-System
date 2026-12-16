# Vehicle Rental Management System (Flask)
A Flask / SQLite portfolio application inspired by the supplied project specification. Indian-inspired saffron, forest green and cream visual identity, regional greetings, Indian pickup cities and INR pricing. All fleet records and registration plates are fictional demo records; no live inventory or payments.

## Run in VS Code (Windows)
Extract the ZIP, open the Vehicle_Rental_Management_System folder in VS Code, and run in the terminal:
```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe app.py
```
Visit http://127.0.0.1:5000. Register a customer account to book. To create an administrator, stop the server (Ctrl+C), run `.venv\Scripts\python.exe -m flask --app app:create_app create-admin`, enter credentials, then restart the server and sign in.

Features: customer registration/login, hashed passwords, CSRF protection, browse/search, profile, reservation estimates, overlap validation, cancellation, admin fleet CRUD, booking status workflow, user directory and completed revenue. Flask blueprints are defined together in app.py for easy setup. SQLite initializes automatically. Illustrations are original generic SVGs, not exact vehicle photographs. No actual source repository or dataset was supplied; this is an independent implementation of the README, with a reduced set of filters and admin reports. Local demo only. For production configure a persistent SECRET_KEY, HTTPS=1 with HTTPS, WSGI server, rate limiting, backups, and privacy/security review. Do not enter real sensitive information in the demo.
