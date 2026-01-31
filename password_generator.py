import random
import string
import mysql.connector
from mysql.connector import Error
from datetime import datetime

class PasswordGenerator:
    def __init__(self):
        self.connection = None
        self.setup_database()
    
    def setup_database(self):
        try:
            self.connection = mysql.connector.connect(
                host='localhost',
                database='password_manager',
                user='root',
                password='12345678'
            )
            
            if self.connection.is_connected():
                cursor = self.connection.cursor()
                
                cursor.execute("CREATE DATABASE IF NOT EXISTS password_manager")
                cursor.execute("USE password_manager")
                
                create_table_query = """
                CREATE TABLE IF NOT EXISTS passwords (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    password VARCHAR(255) NOT NULL,
                    password_type VARCHAR(50) NOT NULL,
                    purpose TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
                cursor.execute(create_table_query)
                self.connection.commit()
                print("Database setup completed successfully!")
                
        except Error as e:
            print(f"Error connecting to MySQL: {e}")
    
    def generate_type1_password(self):
        """Generate password with min 8, max 12 chars, 1 capital, 1 special, 1 number"""
        length = random.randint(8, 12)
        
        # Ensure required characters
        password = [
            random.choice(string.ascii_uppercase),  # 1 capital letter
            random.choice(string.digits),           # 1 number
            random.choice("!@#$%^&*()_+-=[]{}|;:,.<>?")  # 1 special character
        ]
        
        # Fill remaining positions with random characters
        remaining_length = length - 3
        all_chars = string.ascii_letters + string.digits + "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
        for _ in range(remaining_length):
            password.append(random.choice(all_chars))
        
        # Shuffle to randomize positions
        random.shuffle(password)
        return ''.join(password)
    
    def generate_type2_password(self):
        """Generate 4-digit number password"""
        return str(random.randint(1000, 9999))
    
    def generate_type3_password(self):
        """Generate any type password between 8-12 characters"""
        length = random.randint(8, 12)
        all_chars = string.ascii_letters + string.digits + "!@#$%^&*()_+-=[]{}|;:,.<>?"
        return ''.join(random.choice(all_chars) for _ in range(length))
    def save_password(self, password, password_type, purpose):
        """Save password to MySQL database"""
        try:
            if self.connection and self.connection.is_connected():
                cursor = self.connection.cursor()
                insert_query = """
                INSERT INTO passwords (password, password_type, purpose)
                VALUES (%s, %s, %s)
                """
                cursor.execute(insert_query, (password, password_type, purpose))
                self.connection.commit()
                print(f"Password saved successfully! ID: {cursor.lastrowid}")
                return True
        except Error as e:
            print(f"Error saving password: {e}")
            return False
    
    def display_menu(self):
        """Display password type selection menu"""
        print("\n" + "="*50)
        print("         PASSWORD GENERATOR")
        print("="*50)
        print("Choose password type:")
        print("1. Secure Password")
        print("2. 4-Digit PIN")
        print("3. Random Password")
        print("4. View All Passwords")
        print("5. Exit")
        print("="*50)
    
    def view_passwords(self):
        """View all stored passwords"""
        try:
            if self.connection and self.connection.is_connected():
                cursor = self.connection.cursor()
                cursor.execute("SELECT * FROM passwords ORDER BY created_at DESC")
                records = cursor.fetchall()
                
                if records:
                    print("\n" + "="*80)
                    print("                    STORED PASSWORDS")
                    print("="*80)
                    print(f"{'ID':<5} {'Password':<15} {'Type':<20} {'Purpose':<25} {'Created':<15}")
                    print("-"*80)
                    
                    for record in records:
                        print(f"{record[0]:<5} {record[1]:<15} {record[2]:<20} {record[3]:<25} {str(record[4])[:16]:<15}")
                else:
                    print("\nNo passwords found in database.")
                    
        except Error as e:
            print(f"Error retrieving passwords: {e}")
    
    def run(self):
        """Main application loop"""
        while True:
            self.display_menu()
            
            try:
                choice = input("\nEnter your choice (1-5): ").strip()
                
                if choice == '1':
                    password = self.generate_type1_password()
                    password_type = "Secure Password"
                    
                elif choice == '2':
                    password = self.generate_type2_password()
                    password_type = "4-Digit PIN"
                    
                elif choice == '3':
                    password = self.generate_type3_password()
                    password_type = "Random Password"
                    
                elif choice == '4':
                    self.view_passwords()
                    continue
                    
                elif choice == '5':
                    print("BlaBlaBla")
                    break
                    
                else:
                    print("Invalid!")
                    continue
                
                print(f"\nGenerated Password: {password}")
                purpose = input("Enter the purpose for this password: ").strip()
                
                if purpose:
                    if self.save_password(password, password_type, purpose):
                        print(f"Password '{password}' saved for purpose: {purpose}")
                    else:
                        print("Failed to save password to database.")
                else:
                    print("Purpose cannot be empty. Password not saved.")
                    
            except KeyboardInterrupt:
                print("\n\nExiting...")
                break
            except Exception as e:
                print(f"An error occurred: {e}")
    
    def __del__(self):
        """Close database connection when object is destroyed"""
        if self.connection and self.connection.is_connected():
            self.connection.close()

if __name__ == "__main__":
    generator = PasswordGenerator()
    generator.run()