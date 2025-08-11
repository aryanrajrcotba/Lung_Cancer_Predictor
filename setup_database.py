#!/usr/bin/env python3
"""
Database Setup Script for Lung Cancer Predictor
This script will help you set up the MySQL database and tables.
"""

import mysql.connector
from mysql.connector import Error
import os

def create_database():
    """Create the database if it doesn't exist"""
    try:
        # Connect to MySQL server (without specifying database)
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='root'  # Change this to your MySQL password
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            # Create database
            cursor.execute("CREATE DATABASE IF NOT EXISTS lung_cancer_db")
            print("✅ Database 'lung_cancer_db' created successfully or already exists")
            
            # Use the database
            cursor.execute("USE lung_cancer_db")
            print("✅ Using database 'lung_cancer_db'")
            
            cursor.close()
            connection.close()
            return True
            
    except Error as e:
        print(f"❌ Error creating database: {e}")
        return False

def create_tables():
    """Create all required tables"""
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='root',  # Change this to your MySQL password
            database='lung_cancer_db'
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            # Create tables
            tables = [
                """
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    email VARCHAR(100) UNIQUE NOT NULL,
                    password_hash VARCHAR(255) NOT NULL,
                    date_of_birth DATE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    last_login TIMESTAMP NULL,
                    version INT DEFAULT 1
                )
                """,
                """
                CREATE TABLE IF NOT EXISTS medical_history (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_id INT NOT NULL,
                    family_history_of_cancer ENUM('yes', 'no', 'unknown') DEFAULT 'unknown',
                    years_smoking INT DEFAULT 0,
                    packs_per_day DECIMAL(3,1) DEFAULT 0.0,
                    previous_lung_diseases TEXT,
                    occupational_exposure ENUM('yes', 'no', 'unknown') DEFAULT 'unknown',
                    occupational_details TEXT,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    version INT DEFAULT 1,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                )
                """,
                """
                CREATE TABLE IF NOT EXISTS predictions (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    age INT CHECK (age BETWEEN 0 AND 120),
                    gender ENUM('Male', 'Female', 'Other') NOT NULL,
                    smoking ENUM('yes', 'no') NOT NULL,
                    cough ENUM('yes', 'no') NOT NULL,
                    chest_pain ENUM('yes', 'no') NOT NULL,
                    fatigue ENUM('yes', 'no') NOT NULL,
                    shortness_of_breath ENUM('yes', 'no') NOT NULL,
                    prediction VARCHAR(255) NOT NULL,
                    risk_score DECIMAL(5,2) DEFAULT 0.0,
                    prediction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    version INT DEFAULT 1
                )
                """,
                """
                CREATE TABLE IF NOT EXISTS user_predictions (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_id INT,
                    prediction_id INT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL,
                    FOREIGN KEY (prediction_id) REFERENCES predictions(id) ON DELETE CASCADE
                )
                """,
                """
                CREATE TABLE IF NOT EXISTS symptoms (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    description TEXT,
                    severity_scale INT DEFAULT 3 COMMENT 'Scale from 1-5, with 5 being most severe',
                    related_to_lung_cancer BOOLEAN DEFAULT TRUE
                )
                """,
                """
                CREATE TABLE IF NOT EXISTS recommendations (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    risk_level VARCHAR(50) NOT NULL,
                    recommendation_text TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """,
                """
                CREATE TABLE IF NOT EXISTS user_feedback (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_id INT,
                    rating INT CHECK (rating BETWEEN 1 AND 5),
                    feedback_text TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
                )
                """,
                """
                CREATE TABLE IF NOT EXISTS transaction_log (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    transaction_id VARCHAR(36) NOT NULL,
                    table_name VARCHAR(50) NOT NULL,
                    operation_type ENUM('INSERT', 'UPDATE', 'DELETE') NOT NULL,
                    record_id INT NOT NULL,
                    old_values JSON,
                    new_values JSON,
                    user_id INT,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    status ENUM('COMMITTED', 'ROLLED_BACK', 'PENDING') DEFAULT 'PENDING'
                )
                """,
                """
                CREATE TABLE IF NOT EXISTS version_control (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    table_name VARCHAR(50) NOT NULL,
                    record_id INT NOT NULL,
                    version_number INT NOT NULL DEFAULT 1,
                    last_modified TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    modified_by INT,
                    UNIQUE KEY (table_name, record_id)
                )
                """,
                """
                CREATE TABLE IF NOT EXISTS lock_management (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    table_name VARCHAR(50) NOT NULL,
                    record_id INT NOT NULL,
                    lock_type ENUM('SHARED', 'EXCLUSIVE') NOT NULL,
                    lock_holder INT NOT NULL,
                    lock_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    lock_timeout TIMESTAMP,
                    UNIQUE KEY (table_name, record_id)
                )
                """
            ]
            
            for i, table_sql in enumerate(tables, 1):
                try:
                    cursor.execute(table_sql)
                    print(f"✅ Table {i} created successfully")
                except Error as e:
                    print(f"❌ Error creating table {i}: {e}")
            
            # Insert some sample data
            try:
                # Insert sample symptoms
                symptoms_data = [
                    ('Persistent Cough', 'A cough that lasts for weeks or months', 3, True),
                    ('Chest Pain', 'Pain or discomfort in the chest area', 4, True),
                    ('Shortness of Breath', 'Difficulty breathing or feeling breathless', 4, True),
                    ('Fatigue', 'Extreme tiredness that doesn\'t improve with rest', 3, True),
                    ('Weight Loss', 'Unexplained weight loss', 3, True)
                ]
                
                cursor.execute("DELETE FROM symptoms")  # Clear existing data
                for symptom in symptoms_data:
                    cursor.execute(
                        "INSERT INTO symptoms (name, description, severity_scale, related_to_lung_cancer) VALUES (%s, %s, %s, %s)",
                        symptom
                    )
                print("✅ Sample symptoms data inserted")
                
                # Insert sample recommendations
                recommendations_data = [
                    ('Low Risk', 'Continue regular health checkups and maintain a healthy lifestyle.'),
                    ('Medium Risk', 'Consider consulting a healthcare provider for further evaluation.'),
                    ('High Risk', 'Immediate consultation with a healthcare provider is recommended.')
                ]
                
                cursor.execute("DELETE FROM recommendations")  # Clear existing data
                for rec in recommendations_data:
                    cursor.execute(
                        "INSERT INTO recommendations (risk_level, recommendation_text) VALUES (%s, %s)",
                        rec
                    )
                print("✅ Sample recommendations data inserted")
                
            except Error as e:
                print(f"⚠️  Warning: Could not insert sample data: {e}")
            
            connection.commit()
            cursor.close()
            connection.close()
            print("✅ All tables created successfully!")
            return True
            
    except Error as e:
        print(f"❌ Error creating tables: {e}")
        return False

def test_connection():
    """Test the database connection"""
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='root',  # Change this to your MySQL password
            database='lung_cancer_db'
        )
        
        if connection.is_connected():
            print("✅ Database connection successful!")
            cursor = connection.cursor()
            cursor.execute("SELECT VERSION()")
            version = cursor.fetchone()
            print(f"✅ MySQL Version: {version[0]}")
            cursor.close()
            connection.close()
            return True
        else:
            print("❌ Database connection failed!")
            return False
            
    except Error as e:
        print(f"❌ Database connection error: {e}")
        return False

def main():
    print("🚀 Setting up Lung Cancer Predictor Database...")
    print("=" * 50)
    
    # Test if MySQL is running
    print("1. Testing MySQL connection...")
    if not test_connection():
        print("\n❌ MySQL is not running or connection failed!")
        print("Please make sure:")
        print("   - MySQL server is running")
        print("   - MySQL credentials are correct (update the script if needed)")
        print("   - MySQL is accessible on localhost:3306")
        return
    
    print("\n2. Creating database...")
    if not create_database():
        print("❌ Failed to create database!")
        return
    
    print("\n3. Creating tables...")
    if not create_tables():
        print("❌ Failed to create tables!")
        return
    
    print("\n4. Final connection test...")
    if test_connection():
        print("\n🎉 Database setup completed successfully!")
        print("You can now run your Flask application.")
    else:
        print("\n❌ Final connection test failed!")

if __name__ == "__main__":
    main()
