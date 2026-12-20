# main.py
# Hostel Duplicate Entry Detector
# Roll No: 26TEU06R497

from duplicates import load_records, find_duplicates, save_clean_file

DATA_FILE = "hostel.txt"
CLEAN_FILE = "hostel_clean.txt"


def show_menu():
    print("\n========== HOSTEL DUPLICATE ENTRY DETECTOR ==========")
    print("1. View all hostel records")
    print("2. Find duplicate entries")
    print("3. Save clean records")
    print("4. Exit")


def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-4): ").strip()

        try:
            if choice == "1":
                records = load_records(DATA_FILE)
                if not records:
                    print("No valid hostel records found.")
                else:
                    print("\nLINE | STUDENT ID | STUDENT NAME       | ROOM")
                    print("-" * 55)
                    for record in records:
                        print(f"{record['line']:4} | {record['student_id']:<10} | "
                              f"{record['name']:<18} | {record['room']}")

            elif choice == "2":
                records = load_records(DATA_FILE)
                duplicates = find_duplicates(records)
                if not duplicates:
                    print("\nNo duplicate student entries found.")
                else:
                    print("\nDuplicate entries found:")
                    for student_id, items in duplicates.items():
                        print(f"\nStudent ID: {student_id}")
                        for item in items:
                            print(f"  Line {item['line']}: {item['name']} - Room {item['room']}")

            elif choice == "3":
                records = load_records(DATA_FILE)
                duplicates = find_duplicates(records)
                save_clean_file(records, duplicates, CLEAN_FILE)
                print(f"\nClean records saved successfully to '{CLEAN_FILE}'.")

            elif choice == "4":
                print("Thank you for using the Hostel Duplicate Entry Detector!")
                break

            else:
                print("Invalid choice. Please enter a number from 1 to 4.")

        except FileNotFoundError:
            print(f"Error: '{DATA_FILE}' was not found. Keep it in the same folder as main.py.")
        except PermissionError:
            print("Error: Permission denied while accessing a file.")
        except OSError as error:
            print(f"File error: {error}")
        except Exception as error:
            print(f"Unexpected error: {error}")


if __name__ == "__main__":
    main()
