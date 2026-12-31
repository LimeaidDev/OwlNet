<img src="https://github.com/LimeaidDev/PopBox/blob/limedevbranch/assets/logo.png" width="80"/>
<h1>PopBox</h1>

> **Notice:** This README.md is AI slop and will eventually be rewritten

**PopBox** is a modern web app hosting platform that combines easy setup with full web-app interactivity. It gives creators free `*.popbox.site` subdomains and custom domain support while keeping user sites sandboxed and platform authentication cookies isolated to `popbox.site` / `dev.popbox.site`.

> **Status:** Work in Progress (WIP). Core routing, authentication, and database utilities are actively being built out.

## Features (Planned & In Progress)

- **Easy Setup, Full Interactivity:** Host modern interactive web apps without heavy infrastructure setup.
- **Free Subdomains & Custom Domains:** Serve user sites on `*.popbox.site` subdomains or connect custom domains.
- **Isolated Auth & Sandboxed Hosting:** Keep authentication cookies strictly scoped to `popbox.site` / `dev.popbox.site` and isolate user-uploaded site files outside Flask's `templates/` and `static/` directories.
- **Lightweight Architecture:** Built with **Flask** and **SQLite3** for a clean, approachable backend.

## Architecture

```
main.py                    # Flask app factory (create_app()) and entry point
app/
  auth.py                  # Authentication blueprint
  servesitepath.py         # Subdomain/site path serving blueprint
  servesitepathlocal.py    # Local development route serving blueprint (local_test mode)
config/
  environ.py               # Environment variable configuration (BASE_DOMAIN, DEBUG_MODE)
utils/
  users.py                 # User and SQLite3 database helpers (popbox.db)
schema.sql                 # SQLite3 database schema (users, sessions, sites)
```

## Local Setup

1. Clone the repository and move into the project directory.
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Windows: .venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install flask python-dotenv
   ```
4. Create a `.env` file in the project root (never commit `.env`, `*.db`, or `sites/`):
   ```env
   BASE_DOMAIN=localhost
   DEBUG_MODE=local_test
   ```
5. Run the app:
   ```bash
   python main.py
   ```

## Contributing

Contributions are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for local setup details, directory conventions, and PopBox's development guidelines.

## License

See [LICENSE](LICENSE) for license information.
