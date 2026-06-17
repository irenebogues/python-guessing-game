# Intro SQL Project: Starter Business Database

This is a beginner SQL project using SQLite. SQLite is built into Python, so you do not need to install a separate database app.

You will practice:

- Creating tables
- Adding starter data
- Reading data with `SELECT`
- Filtering with `WHERE`
- Sorting with `ORDER BY`
- Connecting tables with `JOIN`
- Summarizing data with `COUNT`, `SUM`, and `GROUP BY`

## Project Story

Imagine you are tracking small client projects. The database has:

- `customers`: people or companies you work with
- `projects`: work connected to each customer
- `tasks`: small pieces of work connected to each project

## How To Run It

Open your terminal and run:

```bash
cd ~/Python/2026_Python_Projects/intro_sql_project
python3 run_project.py
```

That will create a file called `starter_business.db` and print practice query results.

## Files

- `schema.sql`: creates the database tables
- `seed_data.sql`: adds sample data
- `practice_queries.sql`: SQL queries to learn from
- `run_project.py`: runs the project using Python

## Try Your Own Query

After running the project, open the database with:

```bash
sqlite3 starter_business.db
```

Then try:

```sql
.tables
SELECT * FROM projects;
SELECT project_name, status, budget FROM projects;
```

To quit SQLite:

```sql
.quit
```

## Mini Challenges

Try changing `practice_queries.sql`:

- Find all projects in the `Website` project type.
- Show tasks owned by `Irene`.
- Count how many unfinished tasks each project has.
- Show the highest budget project first.
