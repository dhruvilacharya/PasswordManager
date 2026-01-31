# Password Generator with MySQL Storage

A Python-based password generator that creates three types of passwords and stores them in a MySQL database.

## Features

### Password Types:
1. **Secure Password**: 8-12 characters with at least 1 capital letter, 1 special character, and 1 number
2. **4-Digit PIN**: Simple 4-digit numeric password
3. **Random Password**: 8-12 characters with any combination of letters, numbers, and special characters

### Database Storage:
- Stores all generated passwords in MySQL
- Tracks password type and purpose
- Timestamps for when passwords were created
- View all stored passwords

## Prerequisites

1. **Python 3.6+**
2. **MySQL Server** installed and running
3. **pip** for installing Python packages

## Installation

1. Install required Python packages:
```bash
pip install -r requirements.txt
```

2. Make sure MySQL server is running on your system

3. Run the database setup script:
```bash
python setup_database.py
```

4. Update the MySQL credentials in `password_generator.py`:
   - Open `password_generator.py`
   - Find the `setup_database()` method
   - Update the connection parameters:
     ```python
     self.connection = mysql.connector.connect(
         host='localhost',
         database='password_manager',
         user='root',  # Your MySQL username
         password='your_password'  # Your MySQL password
     )
     ```

## Usage

Run the password generator:
```bash
python password_generator.py
```

### Menu Options:
1. **Secure Password**: Generates a password meeting security requirements
2. **4-Digit PIN**: Generates a simple numeric PIN
3. **Random Password**: Generates a random password with mixed characters
4. **View All Passwords**: Display all stored passwords from database
5. **Exit**: Close the application

For each password generated, you'll be prompted to enter its purpose (e.g., "Gmail account", "WiFi password", etc.).

## Database Schema

The application creates a `passwords` table with the following structure:

```sql
CREATE TABLE passwords (
    id INT AUTO_INCREMENT PRIMARY KEY,
    password VARCHAR(255) NOT NULL,
    password_type VARCHAR(50) NOT NULL,
    purpose TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Security Note

This application stores passwords in plain text in the database. For production use, consider implementing encryption for stored passwords.

## Example Usage

```
Choose password type:
1. Secure Password (8-12 chars, 1 capital, 1 special, 1 number)
2. 4-Digit PIN
3. Random Password (8-12 chars, any characters)

Enter your choice: 1
Generated Password: K7#mNp9qR
Enter the purpose for this password: Gmail account
Password saved successfully!
```