from utils import books_db
from datetime import datetime
import math

def calculate_fine(late_days):
    fine = 0
    
    for day in range(1, late_days + 1):
        week = (day - 1) // 7 + 1
        rate = 10 * week
        fine += rate
        
    return fine

def return_book():
    print("\n" + "-"*40)
    print("              RETURN A BOOK")
    print("-"*40)
    
    book_name = input("Enter the Name of the book to return: ").strip().upper()
    
    if book_name not in books_db:
        print("Error: This book does not belong to our library catalog.")
        return
    
    if books_db[book_name]['status'] == 'available':
        print(f"Cannot return '{book_name}' because it has not been issued.")
        return

    issue_date = books_db[book_name]['issue_date']
    allotted_days = books_db[book_name]['allotted_days']
    student_name = books_db[book_name]['student_name']

    return_date = datetime.now()
    days_kept = (return_date - issue_date).days
    
    print(f"\n--- Return Details for '{book_name}' ---")
    print(f"Issued To      : {student_name}")
    print(f"Days Allotted  : {allotted_days}")
    print(f"Actual Days Kept: {days_kept}")

    late_days = days_kept - allotted_days
    
    if late_days > 0:
        fine_amount = calculate_fine(late_days)
        print(f"\nStatus: LATE by {late_days} days.")
        print(f"Fine Applied: ₹{fine_amount}")
    else:
        print("\nStatus: Book Returned ON TIME. No fine applied.")

    
    books_db[book_name] = {
        'status': 'available',
        'student_name': None,
        'issue_date': None,
        'allotted_days': 0
    }
    print(f"\nSuccess : '{book_name}' has been successfully returned.")