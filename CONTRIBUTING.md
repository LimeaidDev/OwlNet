# Contributing to PopBox

> **Notice:** This CONTRIBUTING.md is AI slop and will eventually be rewritten

Thanks for checking out **PopBox**! Here's how to get set up and contribute cleanly.

## Project Structure

- `main.py` — Flask app factory (`create_app()`) and entry point
- `app/` — Blueprints for authentication, subdomain, and local route handling (`auth.py`, `servesitepath.py`, `servesitepathlocal.py`)
- `config/` — Environment variable configuration (`environ.py`: `BASE_DOMAIN`, `DEBUG_MODE`)
- `utils/` — Helper utilities (`users.py`: user/database management using `popbox.db`)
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
4. **Create a local `.env` file** (never commit `.env`, `*.db` files, or user `sites/` folders):
   ```env
   BASE_DOMAIN=localhost
   DEBUG_MODE=local_test
   ```
5. **Run the app:**
   ```bash
   python main.py
   ```

## Guiding Principles

- **Cookie isolation:** Scope platform authentication cookies strictly to `popbox.site` / `dev.popbox.site` so user-hosted `*.popbox.site` subdomains and custom domains never gain access to platform session cookies.
- **Safe static & sandboxed serving:** Keep user-uploaded site files strictly outside Flask's `templates/` and `static/` directories, and treat hosted apps as untrusted/sandboxed content.
- **Easy setup with full interactivity:** Support modern interactive web apps while keeping onboarding and local development straightforward.
- **Clean, modular Python:** Organize routes into Flask blueprints under `app/`, keep shared helpers in `utils/`, keep configuration in `config/`, and prefer clear, well-typed functions over monolithic files.

## Branching & Pull Requests

- Branch off the active development branch using a short, descriptive name (for example, `fix/subdomain-parsing` or `feat/site-editor`).
- Keep pull requests focused—one fix or feature per PR makes review much easier.
- Write a clear title and brief summary explaining what changed and why.
- Double-check that no `.env` files, `*.db` database files, `sites/` contents, or debug prints are included in your diff.

## Reporting Bugs & Suggesting Features

Open a GitHub Issue with:

- **Bugs:** steps to reproduce, expected vs. actual behavior, and any relevant error output or Python version.
- **Features:** the idea, how it fits PopBox's goal of easy setup with full web-app interactivity, and any brief notes on implementation.
