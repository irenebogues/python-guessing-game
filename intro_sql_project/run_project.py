from pathlib import Path
import sqlite3


PROJECT_FOLDER = Path(__file__).parent
DATABASE_FILE = PROJECT_FOLDER / "starter_business.db"


def read_file(file_name):
    return (PROJECT_FOLDER / file_name).read_text(encoding="utf-8")


def create_database(connection):
    connection.executescript(read_file("schema.sql"))
    connection.executescript(read_file("seed_data.sql"))


def get_practice_queries():
    sql_text = read_file("practice_queries.sql")
    query_blocks = sql_text.split(";")
    queries = []

    for block in query_blocks:
        lines = block.strip().splitlines()
        title = "Practice query"
        sql_lines = []

        for line in lines:
            clean_line = line.strip()

            if clean_line.startswith("-- Query:"):
                title = clean_line.replace("-- Query:", "").strip()
            elif clean_line.startswith("--"):
                continue
            else:
                sql_lines.append(line)

        sql = "\n".join(sql_lines).strip()

        if sql:
            queries.append((title, sql))

    return queries


def print_rows(cursor, rows):
    column_names = [description[0] for description in cursor.description]
    widths = [len(column) for column in column_names]

    for row in rows:
        for index, value in enumerate(row):
            widths[index] = max(widths[index], len(str(value)))

    header = " | ".join(column.ljust(widths[index]) for index, column in enumerate(column_names))
    divider = "-+-".join("-" * width for width in widths)

    print(header)
    print(divider)

    for row in rows:
        print(" | ".join(str(value).ljust(widths[index]) for index, value in enumerate(row)))


def run_queries(connection):
    for title, sql in get_practice_queries():
        print()
        print("=" * 72)
        print(title)
        print("=" * 72)

        cursor = connection.execute(sql)
        rows = cursor.fetchall()

        if rows:
            print_rows(cursor, rows)
        else:
            print("No rows found.")


def main():
    if DATABASE_FILE.exists():
        DATABASE_FILE.unlink()

    with sqlite3.connect(DATABASE_FILE) as connection:
        create_database(connection)
        run_queries(connection)

    print()
    print(f"Database created: {DATABASE_FILE.name}")
    print("Next: open practice_queries.sql and try changing one query.")


if __name__ == "__main__":
    main()
