# Knowledge Base & Support Docs API

## Project Overview

This project is a Knowledge Base system designed to organize and manage support documents using PostgreSQL and Python.

It demonstrates database design, SQL queries, relationships, indexing, and Python database connectivity.

## Technologies Used

- Python
- PostgreSQL
- SQL
- Psycopg2
- Python-dotenv
- Git and GitHub

## Database Tables

The database contains five tables:

1. **users** – Stores user information.
2. **categories** – Stores document categories.
3. **tags** – Stores document tags.
4. **documents** – Stores support documents.
5. **document_tags** – Connects documents and tags using a many-to-many relationship.

## Database Relationships

## Entity Relationship Diagram (ERD)

The following diagram shows the database tables and their relationships.

![Knowledge Base ERD](docs/erd.png)

## Project Structure

```text
week1_knowledge_base/
│
├── database/
│   ├── schema.sql
│   ├── seed.sql
│   ├── queries.sql
│   └── indexes.sql
│
├── scripts/
│   └── connect_db.py
│
├── docs/
│   ├── .env.example
│   └── erd.png
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository.
2. Create a Python virtual environment.
3. Install the required packages:

```bash
pip install -r requirements.txt
```

4. Create a PostgreSQL database named `knowledge_base_db`.
5. Configure your `.env` file using `.env.example` as a reference.
6. Execute `schema.sql` to create the database tables.
7. Execute `seed.sql` to insert sample data.
8. Execute `queries.sql` to test the database queries.
9. Execute `indexes.sql` to create and analyze database indexes.

## Run the Python Application

```bash
python scripts/connect_db.py
```

The Python script connects to PostgreSQL, retrieves the number of documents created by each user, displays the results, and closes the database connection.

## Database Optimization

An index was created on the `category_id` column in the documents table to demonstrate query performance analysis using PostgreSQL EXPLAIN.

## Author

Akiba Academy – Phase 2, Week 1 Project