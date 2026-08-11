import mysql.connector


# Connect to MySQL
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root"
    )


# Create database and tables
def create_database():

    conn = get_connection()
    cursor = conn.cursor()

    # Create database
    cursor.execute("""
        CREATE DATABASE IF NOT EXISTS train_booking
    """)

    # Select database
    cursor.execute("USE train_booking")

    # Create trains table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS trains (
            train_id INT AUTO_INCREMENT PRIMARY KEY,
            train_name VARCHAR(100) NOT NULL,
            train_number VARCHAR(20) UNIQUE NOT NULL,
            source VARCHAR(100) NOT NULL,
            destination VARCHAR(100) NOT NULL,
            sleeper_fare DECIMAL(10,2),
            ac3_fare DECIMAL(10,2),
            ac2_fare DECIMAL(10,2),
            ac1_fare DECIMAL(10,2)
        )
    """)

    # Create passengers table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS passengers (
            passenger_id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            age INT NOT NULL,
            gender VARCHAR(20) NOT NULL,
            phone VARCHAR(15) NOT NULL
        )
    """)

    # Create bookings table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            booking_id INT AUTO_INCREMENT PRIMARY KEY,
            passenger_id INT NOT NULL,
            train_id INT NOT NULL,
            from_station VARCHAR(100) NOT NULL,
            to_station VARCHAR(100) NOT NULL,
            journey_date DATE NOT NULL,
            travel_class VARCHAR(20) NOT NULL,
            fare DECIMAL(10,2) NOT NULL,
            booking_status VARCHAR(30) DEFAULT 'Confirmed',

            FOREIGN KEY (passenger_id)
                REFERENCES passengers(passenger_id),

            FOREIGN KEY (train_id)
                REFERENCES trains(train_id)
        )
    """)

    conn.commit()

    cursor.close()
    conn.close()

    print("✅ MySQL database created successfully!")
    print("✅ Tables created successfully!")


if __name__ == "__main__":
    create_database()