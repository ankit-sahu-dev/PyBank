# PyBank 2.0

A command-line banking management system built using Python and PostgreSQL.

## Features

- Customer account creation
- Savings and current accounts
- Deposit and withdrawal operations
- Balance inquiry
- Transaction history
- Customer and account details
- Total account count
- Input validation and exception handling
- Persistent database storage

## Technologies Used

- Python
- PostgreSQL
- Psycopg2
- SQL
- Git and GitHub

## Database Architecture

The application uses three relational tables:

- customers
- accounts
- transactions

Tables are connected using primary and foreign keys.

## Installation and Setup

1. Install Python and PostgreSQL.
2. Clone or download this repository.
3. Install dependencies:

   `pip install -r requirements.txt`

4. Create a PostgreSQL database named `PyBank_db`.
5. Execute `schema.sql` using pgAdmin.
6. Run the application:

   `python main.py`

7. Enter your PostgreSQL password when prompted.

## Version 2.0 Improvements

- Migrated from JSON storage to PostgreSQL.
- Implemented relational database management.
- Added SQL JOIN operations.
- Implemented database commit and rollback.
- Improved transaction management.

## Future Improvements

- Customer authentication
- Admin dashboard
- Graphical user interface
- REST API integration

## Developer

Ankit Sahu

Computer Science and Engineering Student

This project was developed for educational purposes.