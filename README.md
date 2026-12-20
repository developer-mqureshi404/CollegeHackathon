# HackVerse college hackathon
Reference-inspired dark green responsive website with Flask and SQLite. No external database account needed.
## Windows setup (PowerShell)
1. Extract ZIP and open the CollegeHackathon_Multipage folder in VS Code.
2. Open terminal and run:
   python -m pip install -r requirements.txt
   $env:ADMIN_PASSWORD = 'replace-with-a-long-unique-password'
   python app.py
3. Open http://127.0.0.1:5000 in your browser.
4. Register a sample team. Open http://127.0.0.1:5000/admin and sign in with your configured password.
5. View registrations and export CSV. SQLite creates hackathon.db automatically.
## Customize
Edit the individual HTML files in static/ for college name, dates, prizes, team and logo. Replace gallery placeholders in static/app.js with authorized college images. Edit static/style.css for colors. All event details are sample or pending, not confirmed college information.
## Deployment
Local development starter, not production hardened. Before public launch use HTTPS, a production WSGI server, persistent SECRET_KEY, login and registration rate limits, CSRF protection, backups, access controls, privacy notice and load testing. Do not publish student information. No payment, email verification or capacity guarantee is implemented.

## Pages
Home /, /about, /events, /challenges, /workshops, /team, /gallery, /faq, /register, /admin. Each is a separate HTML document served by Flask.
