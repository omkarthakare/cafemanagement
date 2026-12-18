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
