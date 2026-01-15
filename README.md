# Flask Movie Project

Flask Movie Project is a movie collection and review web application built in **Python** using the **Flask** framework.  
It allows users to search for movies via an external API, add them to a local database, and manage personal ratings and reviews.

This project was intentionally built to reinforce core Flask fundamentals and backend web development concepts, including database modeling, form handling, and third-party API integration.

---

## Purpose

The goal of this project was to:
- Reinforce foundational **Flask** and **Python** concepts
- Practice building a full CRUD web application
- Work with **SQLAlchemy ORM** and relational data
- Integrate a real-world third-party API (TMDB)
- Gain experience with server-side rendering using Jinja templates

The project emphasizes clarity, separation of concerns, and practical backend patterns commonly used in Flask applications.

---

## Features

- Search for movies by title using the TMDB API
- Add selected movies to a personal collection
- Edit movie ratings and reviews
- Delete movies from the database
- Automatically rank movies by rating
- Persist movie data locally using SQLite
- Display movie posters and metadata

---

## Technologies Used

- **Python 3.13**
- **Flask**
- **Flask-Bootstrap**
- **Flask-SQLAlchemy**
- **Flask-WTF / WTForms**
- **SQLite**
- **SQLAlchemy ORM**
- **TMDB API**
- Git & GitHub for version control

---
### TMDB API Token

This application uses The Movie Database (TMDB) API.

To run the project, users must supply their own TMDB **Bearer Token**:

1. Create an account at https://www.themoviedb.org/
2. Navigate to Account → Settings → API
3. Generate a TMDB API key
4. Copy the **Bearer Token (v4 auth)**

Set the token as an environment variable before running the app.

---

```md
## Project Structure
templates/        Jinja HTML templates
static/           CSS and static assets
instance/         SQLite database storage
main.py           Application entry point
requirements.txt  Python dependencies
.gitignore        Git ignore rules

