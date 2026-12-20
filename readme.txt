HOSTEL DUPLICATE ENTRY DETECTOR
Roll Number: 26TEU06R497
Project ID: S09-D03

FILES
1. main.py       - Menu and program control
2. duplicates.py - Functions to load, detect and clean records
3. hostel.txt    - Sample hostel records

HOW TO RUN
1. Keep all three files in the same folder.
2. Open this folder in VS Code.
3. Open main.py.
4. Run: python main.py

MENU
1 - View all records
2 - Find duplicate entries
3 - Save clean records to hostel_clean.txt
4 - Exit

RECORD FORMAT
StudentID|StudentName|RoomNumber

Duplicate rule:
Student IDs are compared after removing extra spaces and ignoring letter case.
The first occurrence is kept in hostel_clean.txt.
The sample data is fictional.
