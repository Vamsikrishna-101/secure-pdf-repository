# 🔐 Secure PDF Repository

![Tests](https://github.com/Vamsikrishna-101/secure-pdf-repository/actions/workflows/tests.yml/badge.svg)

A Django app where each user uploads and manages their own private PDF files.

![Screenshot](docs/screenshot.png)

## Features
- Sign up, log in, log out
- Upload, view, search, rename, download and delete PDFs
- Per-user authorization: other users' files return 404
- Upload checks for file type and size (10 MB)
- CSRF protection and hashed passwords through Django

## Tech stack
Python, Django (MVT and ORM), SQLite, HTML, CSS

## Run it
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000

## Test it
```bash
python manage.py test
```

This setup is for local use. A deployment would need `DJANGO_DEBUG=0`, a fixed `DJANGO_SECRET_KEY`, HTTPS and a production server.

## Quick start on Windows
Double-click `run.bat`.
