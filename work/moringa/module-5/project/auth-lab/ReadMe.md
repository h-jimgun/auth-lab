# Productivity App - Full Auth Flask Backend

## Description
A secure RESTful Flask API backend for a productivity app. This application allows users to register, log in, and manage their own personal notes. It features session-based authentication, password hashing with Bcrypt, full CRUD operations for user-owned resources, and pagination.

## Installation & Setup
1. Clone the repository.
2. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install the dependencies
   ```bash
   pip install -r requirements.txt
   ```

4. Set up the Flask Application
   ```bash
   export FLASK_APP=app.py
   flask db init
   flask db migrate -m "Initial migration"
   flask db upgrade
   ```
5. Seed the database with fake data for testing
   ```bash
   python seed.py
   ```

## How to Run

Start the Flask Development server:
```bash
python app.py
```
The server will run on *http://127.0.0.1:8080*

## API Endpoints

### Authentication
* **POST /signup -** Register a new user. Expects JSON: *{"username": "...", "password": "..."}*
* **POST /login -** Log in an existing user. Expects JSON: *{"username": "...", "password": "..."}*
* **DELETE /logout -** Log out the current user.

### Notes (User-Owned Resource)
All note routes require the user to be logged in (valid session cookie).

* **GET /notes?page=1&per_page=10 -** Retrieve a paginated list of the logged-in user's notes.
* **POST /notes -** Create a new note. Expects JSON: *{"title": "...", "content": "..."}*
* **PATCH /notes/<id> -** Update a specific note. Expects JSON: *{"title": "...", "content": "..."}*
* **DELETE /notes/<id> -** Delete a specific note.

### Security & Access Control
* **Passwords:** Hashed securely using Flask-Bcrypt.
* **Sessions:** Used to track logged-in users securely.
* **Access Control:** Users can only view, update, or delete their own notes. Attempting to access another user's note returns a *404 Not Found* (to hide the existence of the resource).