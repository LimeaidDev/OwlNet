# Contributing to PopBox

Thanks for checking out **PopBox**! Here's how to get set up and contribute cleanly.

## Project Structure

- `main.py` — Flask app factory (`create_app()`) and entry point
- `app/` — Blueprints for authentication, subdomain, and local route handling (`auth.py`, `servesitepath.py`, `servesitepathlocal.py`)
- `config/` — Environment variable configuration (`environ.py`: `BASE_DOMAIN`, `DEBUG_MODE`)
- `utils/` — Helper utilities (`users.py`: user/database management)
- `schema.sql` — SQLite3 database schema (`users`, `sessions`, `sites`)

## Local Setup

1. **Fork and clone** the repository, then move into the project directory.
2. **Create a virtual environment and activate it:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Windows: .venv\Scripts\activate
   ```
3. **Install dependencies** (currently `flask` and `python-dotenv`; a `requirements.txt` will be added as the project grows):
   ```bash
   pip install flask python-dotenv
   ```
4. **Create a local `.env` file** (never commit `.env`, `.db` files, or user `sites/` folders):
   ```env
   BASE_DOMAIN=localhost
   DEBUG_MODE=local_test
   ```
5. **Run the app:**
   ```bash
   python main.py
   ```

## Branching & Pull Requests

- Branch off **`main`** using a short, descriptive name (for example, `fix/subdomain-parsing` or `feat/site-editor`).
- Keep pull requests focused—one fix or feature per PR makes review much easier.
- Write a clear title and brief summary explaining **what** changed and **why**.
- Keep PopBox's core principles in mind: **easy setup**, **full web-app interactivity**, custom `*.popbox.site` subdomains and custom domains, and keeping user-uploaded files strictly outside `templates/` and `static/`.
- Double-check that no `.env` files, database files, or debug prints are included in your diff.

## Reporting Bugs & Suggesting Features

Open a GitHub Issue with:
- **Bugs:** steps to reproduce, expected vs. actual behavior, and any relevant error output or Python version.
- **Features:** the idea, how it fits PopBox's goal of easy setup with full web-app interactivity, and any brief notes on implementation.

## Project Structure

- `main.py` — Flask app factory (`create_app()`) and entry point
- `app/routes/` — Blueprints for subdomain and local route handling
- `config/environ.py` — Environment variable configuration (`BASE_DOMAIN`, `DEBUG_MODE`)
- `schema.sql` — SQLite3 database schema (`users`, `sessions`, `sites`)

## Local Setup

1. **Fork and clone** the repository, then move into the project directory.
2. **Create a virtual environment and activate it:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Windows: .venv\Scripts\activate
   ```
3. **Install dependencies** (currently `flask` and `python-dotenv`; a `requirements.txt` will be added as the project grows):
   ```bash
   pip install flask python-dotenv
   ```
4. **Create a local `.env` file** (never commit `.env`, `.db` files, or user `sites/` folders):
   ```env
   BASE_DOMAIN=localhost
   DEBUG_MODE=local_test
   ```
5. **Run the app:**
   ```bash
   python main.py
   ```

## Branching & Pull Requests

- Branch off **`main`** using a short, descriptive name (for example, `fix/subdomain-parsing` or `feat/site-editor`).
- Keep pull requests focused—one fix or feature per PR makes review much easier.
- Write a clear title and brief summary explaining **what** changed and **why**.
- Keep OwlNet's core principles in mind: **Web 1.0 simplicity**, **internal-only links**, and keeping user-uploaded files strictly outside `templates/` and `static/`.
- Double-check that no `.env` files, database files, or debug prints are included in your diff.

## Reporting Bugs & Suggesting Features

Open a GitHub Issue with:
- **Bugs:** steps to reproduce, expected vs. actual behavior, and any relevant error output or Python version.
- **Features:** the idea, how it fits OwlNet's Web 1.0 goal, and any brief notes on implementation.
