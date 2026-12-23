# Django CSV Data Analytics Web App

A local Django web application that lets users upload CSV files and perform interactive data exploration, numerical calculations, and visualizations using **Pandas**, **NumPy**, and **Matplotlib**.

## Features

- **CSV File Upload (`/`)**: Upload any `.csv` file; stored locally via Django `FileSystemStorage` and tracked across pages using sessions.
- **Pandas Analysis (`/pandas/`)**:
  - View the full dataset, `head()`, or `tail()` as formatted HTML tables
  - Inspect dataset shape and column names
  - Generate summary statistics with `describe()`
- **NumPy Calculations (`/numpy/`)**:
  - Convert numeric columns to NumPy arrays
  - Calculate **Sum**, **Average**, **Maximum**, and **Minimum**
- **Matplotlib Visualizations (`/matplotlib/`)**:
  - Select X-axis and numeric Y-axis columns dynamically
  - Generate in-memory Base64 PNG charts (**Line**, **Bar**, and **Pie** charts)

## Tech Stack

- **Backend**: Python 3.12, Django
- **Data Analysis**: Pandas, NumPy
- **Visualization**: Matplotlib (`Agg` non-GUI backend)
- **Frontend**: HTML5, CSS3, Django Templates
- **Database**: SQLite (for Django session storage)

## Project Structure

```text
python_django_dataanalysis/
├── DataAnalytics/        # Project configuration (settings, main urls, wsgi/asgi)
├── analysis/             # Core app (views, app urls)
├── static/               # Stylesheet (style.css)
├── templates/            # HTML templates (home, pandas, numpy, matplotlib)
├── manage.py
├── requirements.txt
└── .gitignore
