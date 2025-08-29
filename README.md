# AI Superapp Test Project

This is a Django-based web application with Google OAuth login using django-allauth. It includes a profile page and a home page.

## Project Overview
This project is a simple web app built with Django, utilizing django-allauth for Google authentication. The app redirects authenticated users to the home page (`/`) and provides a profile view.

## Installation

### Prerequisites
- Python 3.10 or higher
- Git

### Setup on Windows
1. Clone the repository:
   ```bash
   git clone https://github.com/Abror5555/ai-superapp-backend.git
   cd AI_superapp_test
   ```
2. Create a virtual environment:
   ```bash
   python -m venv env
   env\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up environment variables (e.g., Google OAuth credentials) in a `.env` file or `settings.py`.
5. Apply migrations:
   ```bash
   python manage.py migrate
   ```
6. Run the server:
   ```bash
   python manage.py runserver
   ```

### Setup on Linux
1. Clone the repository:
   ```bash
   git clone https://github.com/Abror5555/ai-superapp-backend.git
   cd AI_superapp_test
   ```
2. Create a virtual environment:
   ```bash
   python3 -m venv env
   source env/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up environment variables (e.g., Google OAuth credentials).
5. Apply migrations:
   ```bash
   python3 manage.py migrate
   ```
6. Run the server:
   ```bash
   python3 manage.py runserver
   ```

### requirements.txt
Create a `requirements.txt` file with the following content and install it using the above commands:
```
Django==5.2.5
django-allauth==65.11.1
```

## Running the Application
- After installation, open `http://127.0.0.1:8000/` in your browser.
- Log in with Google to access the home and profile pages.

## How It Was Built
This app was developed using Django with django-allauth for Google OAuth integration. Templates were created for login, logout, profile, and home pages, styled with basic CSS. The project uses a virtual environment for dependency management.