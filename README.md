A professional, command-line interface (CLI) application built with Python to manage library operations. This system allows for tracking book inventory, issuing books to students, calculating progressive fines for late returns, and viewing the current library catalog.

## 🚀 Features

- **Add New Books**: Easily expand the library inventory.
- **Dynamic Catalog**: View all books with real-time status (Available vs. Issued).
- **Issuance Tracking**: Log student names and set return deadlines.
- **Progressive Fine System**: A sophisticated fine calculator that increases rates weekly:
  - 1st Week: ₹10/day
  - 2nd Week: ₹20/day
  - 3rd Week: ₹60/day
  - Rates continue to multiply per week late.
- **Automated Returns**: Automatically resets book status and calculates dues upon return.

## 📂 Project Structure

- `main.py`: The central entry point featuring the main menu loop.
- `add_books.py`: Logic for adding new titles to the database.
- `issue_book.py`: Handles the book issuance process and displays fine policies.
- `return_book.py`: Logic for returns, including the fine calculation algorithm.
- `show_books.py`: Formats and displays the library catalog.
- `utils.py`: Contains the central data structure (`books_db`) used for storage.

## 🛠️ Installation & Usage

1. **Prerequisites**: Ensure you have Python 3.x installed on your system.
2. **Clone the repository**:
   ```bash
   git clone [https://github.com/your-username/library-management-system.git](https://github.com/your-username/library-management-system.git)
   cd library-management-system
   ```
3. **Run the application**:
   ```bash
   python main.py
   ```

## 💻 How It Works

The system uses a centralized dictionary-based "database" stored in `utils.py`. Data is managed across modules using standardized keys:
- `status`: 'available' or 'issued'
- `student_name`: Name of the borrower
- `issue_date`: Timestamp of issuance
- `allotted_days`: Deadline for returning the book

### Fine Calculation Logic
The fine is calculated using a cumulative weekly multiplier:
```python
def calculate_fine(late_days):
    fine = 0
    for day in range(1, late_days + 1):
        week = (day - 1) // 7 + 1
        rate = 10 * week # Increases every 7 days
        fine += rate
    return fine
```

## 📝 License
This project is open-source and available under the [MIT License](LICENSE).
"""

# Write the content to a file
with open("README.md", "w") as f:
    f.write(readme_content)
