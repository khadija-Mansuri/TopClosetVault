# TopClosetVault

A luxury pre-owned fashion storefront and consignment platform built with Django 5.2.4 and Bootstrap 5.

## Week 1 – Project Setup & Initial Architecture
GitHub Repository: https://github.com/khadija-Mansuri/TopClosetVault

### Step 1 – Project Initialization & App Structure
### Step 1 – Project Initialization & App Structure
Initialized the `TopClosetVault` Django project with 7 focused apps (`core`, `accounts`, `catalog`, `cart`, `orders`, `consignments`, `shipping`). Removed the empty `authenticity` and `valuation` boilerplate apps and grouped their planned functionality into the single `consignments` app as suggested in the Week 1 review.

### Step 2 – Environment Setup & Configuration
- Created and activated a Python virtual environment (`venv`).
- Installed required dependencies (Python 3.11.3, Django 5.2.4).
- Configured a `.env` file to securely store `SECRET_KEY` and `DEBUG` outside version control.

### Step 3 – Initial Page Check & GitHub Verification
- Verified that `base.html` and the initial home page render responsively on both desktop and mobile viewports.
- Confirmed via `.gitignore` and `git status` that `db.sqlite3`, `venv/`, `__pycache__/`, and `.env` are excluded from the GitHub push.