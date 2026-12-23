# Database Health Monitor

## Project Overview
Database Health Monitor is a Python-based application that connects to MongoDB and checks database health.

## Features
1. **Slow Query Detection:** Measures query execution time and identifies queries exceeding a configured threshold.
2. **Duplicate Record Detection:** Identifies duplicate customer email addresses.
3. **Database Integrity Check:** Detects orders referencing customers that do not exist.
4. **Health Report Generation:** Generates a text report containing monitoring results.

## Technologies Used
- Python 3.13
- MongoDB Atlas
- PyMongo
- Python Dotenv

## Project Structure
```text
DatabaseHealthMonitor/
├── main.py
├── database.py
├── setup_data.py
├── slow_query.py
├── duplicate_check.py
├── integrity_check.py
├── report.py
├── requirements.txt
├── .env
└── .gitignore
```

## Installation

1. Install Python.
2. Install the required packages:

```bash
python -m pip install -r requirements.txt
```

3. Configure your MongoDB connection in `.env`:

```text
MONGODB_URI=your_mongodb_connection_string
DB_NAME=database_health_monitor
```

4. Insert sample data:

```bash
python setup_data.py
```

5. Run the application:

```bash
python main.py
```

## Output
The application displays database health results and generates `database_health_report.txt`.

## Note
The slow-query feature currently measures client-side query execution time, including network overhead. It is a basic monitoring implementation, not MongoDB server-side profiler monitoring.