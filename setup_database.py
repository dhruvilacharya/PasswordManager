import mysql.connector
from mysql.connector import Error

def setup_database():
    """Setup MySQL database and table for password manager"""
    try:
        # Connect to MySQL server (without specifying database)
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password=input("12345678")
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            # Create database
            cursor.execute("CREATE DATABASE IF NOT EXISTS password_manager")
            print("Database 'password_manager' created successfully!")
            
            # Use the database
            cursor.execute("USE password_manager")
            
            # Create table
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
            print("Table 'passwords' created successfully!")
            
            connection.commit()
            print("Database setup completed!")
            
    except Error as e:
        print(f"Error: {e}")
    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()

if __name__ == "__main__":
    setup_database()