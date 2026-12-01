"""
Campus Lost & Found Management System
Course : Computational Thinking and Programming (2026CSAE100)
Univ.  : Bennett University

A menu-driven program to register found items, search records,
view all records and update item status. Data is stored in a CSV file.
"""

import csv

FILE = "lost_and_found.csv"
FIELDS = ["item_id", "item", "category", "location", "status"]
CATEGORIES = ["Electronics", "Academic", "Personal", "Accessories", "Other"]
STATUSES = ["Unclaimed", "Claimed"]
SEARCH_FIELDS = {
    "1": ("All fields", ["item_id", "item", "category", "location"]),
    "2": ("Item ID", ["item_id"]),
    "3": ("Category", ["category"]),
    "4": ("Location", ["location"]),
}


# ---------------------------------------------------------------- file handling
def load_items():
    """Read all records from the CSV file. Returns a list of dictionaries."""
    try:
        with open(FILE, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        return []          # first run: no file yet
    except (csv.Error, UnicodeDecodeError):
        print("Warning: data file is damaged. Starting with an empty list.")
        return []


def save_items(records):
    """Write all records back to the CSV file. Returns True on success."""
    try:
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(records)
        return True
    except OSError:
        print("Error: could not save to", FILE)
        return False


# ------------------------------------------------------------------ validation
def normalize_choice(text, allowed):
    """Return the matching value from `allowed` (case-insensitive) or None."""
    text = text.strip().lower()
    for option in allowed:
        if option.lower() == text:
            return option
    return None


def validate_item(item, category, location):
    """Check a new record. Returns (is_valid, message)."""
    if item.strip() == "":
        return False, "Item name cannot be blank."
    if len(item.strip()) > 50:
        return False, "Item name is too long (maximum 50 characters)."
    if normalize_choice(category, CATEGORIES) is None:
        return False, "Category must be one of: " + ", ".join(CATEGORIES) + "."
    if location.strip() == "":
        return False, "Location cannot be blank."
    return True, "OK"


def generate_item_id(records):
    """Create the next unique ID such as LF105."""
    highest = 100
    for record in records:
        code = record["item_id"]
        if code.startswith("LF") and code[2:].isdigit():
            highest = max(highest, int(code[2:]))
    return "LF" + str(highest + 1)


# ------------------------------------------------------------------ operations
def add_item(item, category, location):
    """Validate and save a new found item. Returns (success, message)."""
    valid, message = validate_item(item, category, location)
    if not valid:
        return False, message
    records = load_items()
    new_id = generate_item_id(records)
    records.append({
        "item_id": new_id,
        "item": item.strip(),
        "category": normalize_choice(category, CATEGORIES),
        "location": location.strip(),
        "status": "Unclaimed",
    })
    if save_items(records):
        return True, new_id
    return False, "Record could not be saved."


def search_items(query, field_keys=None):
    """Sequential search. Returns a list of matching records."""
    if field_keys is None:
        field_keys = SEARCH_FIELDS["1"][1]
    query = query.lower().strip()
    matches = []
    if query == "":
        return matches
    for record in load_items():
        text = " ".join([record[key] for key in field_keys]).lower()
        if query in text:
            matches.append(record)
    return matches


def update_status(item_id, new_status):
    """Change the status of one item. Returns (success, message)."""
    status = normalize_choice(new_status, STATUSES)
    if status is None:
        return False, "Status must be Unclaimed or Claimed."
    records = load_items()
    for record in records:
        if record["item_id"].lower() == item_id.strip().lower():
            record["status"] = status
            if save_items(records):
                return True, record["item_id"] + " is now " + status + "."
            return False, "Status could not be saved."
    return False, "No item found with ID " + item_id.strip() + "."


# --------------------------------------------------------------------- display
def print_item(record):
    print("ID:", record["item_id"])
    print("Item:", record["item"])
    print("Category:", record["category"])
    print("Location:", record["location"])
    print("Status:", record["status"])


def view_items():
    records = load_items()
    if not records:
        print("No records available.")
        return
    print(f"{'ID':<8}{'Item':<24}{'Category':<13}{'Location':<18}{'Status'}")
    print("-" * 70)
    for r in records:
        print(f"{r['item_id']:<8}{r['item']:<24}{r['category']:<13}"
              f"{r['location']:<18}{r['status']}")


# ------------------------------------------------------------------- menu code
def show_menu():
    print("\n--- CAMPUS LOST & FOUND ---")
    print("1. Add found item")
    print("2. Search item")
    print("3. View all items")
    print("4. Update status")
    print("5. Exit")


def read_choice():
    """Read the menu choice as an integer; return None if it is not a number."""
    try:
        return int(input("Enter choice: "))
    except ValueError:
        return None


def handle_add():
    item = input("Enter item name: ")
    category = input("Enter category (" + "/".join(CATEGORIES) + "): ")
    location = input("Enter found location: ")
    success, message = add_item(item, category, location)
    if success:
        print("Record saved. Item ID:", message)
    else:
        print("Invalid input:", message)


def handle_search():
    print("Search by: 1) All fields  2) Item ID  3) Category  4) Location")
    option = input("Enter option (default 1): ").strip() or "1"
    if option not in SEARCH_FIELDS:
        print("Invalid search option.")
        return
    query = input("Enter search keyword: ")
    if query.strip() == "":
        print("Invalid input: search keyword cannot be blank.")
        return
    matches = search_items(query, SEARCH_FIELDS[option][1])
    if not matches:
        print("No matching record found.")
        return
    print("Match found:" if len(matches) == 1 else f"{len(matches)} matches found:")
    for record in matches:
        print_item(record)
        print()
    print("Search completed successfully.")


def handle_update():
    item_id = input("Enter item ID: ")
    new_status = input("Enter new status (Unclaimed/Claimed): ")
    success, message = update_status(item_id, new_status)
    print(("Status updated. " if success else "Update failed: ") + message)


def main():
    while True:
        show_menu()
        try:
            choice = read_choice()
            if choice == 1:
                handle_add()
            elif choice == 2:
                handle_search()
            elif choice == 3:
                view_items()
            elif choice == 4:
                handle_update()
            elif choice == 5:
                print("Thank you for using Campus Lost & Found. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number from 1 to 5.")
        except (EOFError, KeyboardInterrupt):
            print("\nProgram closed.")
            break


if __name__ == "__main__":
    main()
