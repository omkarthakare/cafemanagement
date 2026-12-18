# Cafe Management System

**Live Demo:** [https://cafemanagement-iota.vercel.app/](https://cafemanagement-iota.vercel.app/)  
*(Click the link above to open the deployed project.)*

A Django-based web application for managing cafe operations, deployed on Vercel.

## Tech Stack
- **Backend:** Python, Django
- **Database:** SQLite3
- **Deployment:** Vercel

## Project Structure
```text
cafemanagement/
├── cafe/             # Core cafe application
├── cafe_mgmt/        # Project settings & configuration
├── .env.example      # Environment variable template
├── build_files.sh    # Vercel build script
├── manage.py         # Django management script
├── requirements.txt  # Python dependencies
└── vercel.json       # Vercel deployment config
```

## Local Setup

1. **Clone the repository**
   ```bash
   git clone [https://github.com/omkarthakare/cafemanagement.git](https://github.com/omkarthakare/cafemanagement.git)
   cd cafemanagement
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS/Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   Copy `.env.example` to `.env` and fill in your values.

5. **Run migrations and start the server**
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```
   Open `http://127.0.0.1:8000/` in your browser.

## Author
- **Omkar Thakare** — [@omkarthakare](https://github.com/omkarthakare)
