# duplicates.py
# Functions for loading, detecting and cleaning hostel records.

def normalize(value):
    """Remove extra spaces and ignore capital/small-letter differences."""
    return " ".join(value.split()).casefold()


def load_records(filename):
    """
    Read hostel.txt.
    Format of each line: StudentID|StudentName|RoomNumber
    Malformed or empty lines are skipped with a clear message.
    """
    records = []

    with open(filename, "r", encoding="utf-8") as file:
        for line_number, raw_line in enumerate(file, start=1):
            line = raw_line.strip()

            if not line:
                continue

            parts = line.split("|")
            if len(parts) != 3:
                print(f"Skipping invalid record at line {line_number}.")
                continue

            student_id, name, room = [part.strip() for part in parts]

            if not student_id or not name or not room:
                print(f"Skipping incomplete record at line {line_number}.")
                continue

            records.append({
                "line": line_number,
                "student_id": student_id,
                "name": name,
                "room": room
            })

    return records


def find_duplicates(records):
    """
    Find repeated student IDs using a dictionary.
    Student IDs are compared after extra spaces are removed
    and letter case is ignored.
    """
    grouped = {}

    for record in records:
        key = normalize(record["student_id"])
        grouped.setdefault(key, []).append(record)

    duplicates = {}
    for key, items in grouped.items():
        if len(items) > 1:
            duplicates[key] = items

    return duplicates


def save_clean_file(records, duplicates, output_filename):
    """
    Keep the first occurrence of each student ID and save
    one clean record per student.
    """
    seen = set()
    duplicate_keys = set(duplicates.keys())

    with open(output_filename, "w", encoding="utf-8") as file:
        for record in records:
            key = normalize(record["student_id"])
            if key not in seen:
                seen.add(key)
                file.write(
                    f"{record['student_id']}|{record['name']}|{record['room']}\n"
                )
