# CP Analytics — CodeChef Analytics

A web-based competitive programming analytics platform focused on
CodeChef profiles, contest performance, rating history, and profile
comparison.

## Features

- CodeChef profile lookup
- Current and maximum rating
- Contest participation statistics
- Rating history
- Rating progression chart
- Contest performance analytics
- Average rank and average rating
- Rating increases and decreases
- Recent rating trend
- Rating volatility
- Best and worst contests
- Comparison of two CodeChef profiles
- SQLite database for locally stored profile and contest data
- Automatic refresh of existing profiles

## Tech Stack

### Backend

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic

### Frontend

- HTML
- CSS
- JavaScript
- Chart.js

## Project Structure

```text
app/
├── api/
│   └── routes/
├── database/
├── models/
├── repositories/
├── schemas/
├── services/
│   └── platforms/
├── static/
└── main.py

requirements.txt
test_codechef.py
.gitignore
README.md