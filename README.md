 # Campus Lost & Found Management System

A menu-driven Python program that lets students record found items on campus, search existing records and track whether an item has been claimed. Records are stored in a CSV file, so data stays available after the program closes.

**Course:** Computational Thinking and Programming (2026CSAE100), Bennett University
**Academic year:** 2026-27

## Problem
Lost-and-found information on campus is usually spread across informal messages and class groups, so it is hard to search or track. This project gives a simple, structured record system.

## Features
- Add a found item (validated input, automatic unique ID such as `LF105`)
- Search by keyword across all fields, or only by item ID, category or location
- View all records in a table
- Update an item's status (`Unclaimed` / `Claimed`)
- Persistent storage in `lost_and_found.csv`
- Error handling for missing file, bad menu input and blank fields

## Python concepts used
Variables and data types, conditionals, `while`/`for` loops, lists and dictionaries, functions, string methods, file handling (`csv`), exception handling, and unit testing (`unittest`).

## How to run
Requires Python 3.8 or later. No external libraries are needed.

```bash
python lost_and_found.py
```

Menu:

```
1. Add found item
2. Search item
3. View all items
4. Update status
5. Exit
```

## Run the tests
```bash
python test_lost_and_found.py
```

## Files
| File | Purpose |
|------|---------|
| `lost_and_found.py` | Main program |
| `lost_and_found.csv` | Sample data / storage file |
| `test_lost_and_found.py` | Automated tests (13 test cases) |
| `Bennett_Python_Project_Report_Milestone2_...pdf` | Final project report |
| `README.md` | Project description |

## Team
- Shubham Kaushik (S26CSEU3248)
- Satakshi  Pal (S26CSEU3295)
- Aryan Yadav (S26CSEU3260)
- Latika Nagar(S26CSEU3297)
- Jiya Singh (S26CSEU3243)

## Future improvements
Graphical interface, login-based access, notifications, image upload, a date-found field and SQLite storage.
