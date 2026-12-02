# Stair 2 — Data & Files

Programs that *remember* data between runs, plus a first look at CSV and SQL.

## What I learned
Reading and writing files (`open` with `"r"`, `"w"`, `"a"`), why `"w"` erases and `"a"` appends,
graceful error handling with `try`/`except`, dictionaries (key → value), reading CSV files as
dictionaries, and a taste of SQL with sqlite3 (`SELECT ... FROM ... WHERE`).

## The programs
| File | What it does |
|------|--------------|
| `remember.py` | Appends a line to a file each run and prints the whole file — shows data surviving across runs. |
| `notes.py` | A notebook app: add notes (append), read all notes, quit. Handles a missing file with `try`/`except`. |
| `dict_demo.py` | Builds a dictionary about me and prints a sentence from its values. |
| `people.csv` | Sample data: name, city, age for a few people. |
| `csv_demo.py` | Reads `people.csv` with `csv.DictReader`, prints each person, and averages their ages. |
| `sql_demo.py` | Creates a sqlite table, inserts people, and queries them with SQL (`WHERE`). |

## How to run
```
python3 notes.py     # the notebook app
python3 csv_demo.py  # read the CSV
python3 sql_demo.py  # query with SQL
```
