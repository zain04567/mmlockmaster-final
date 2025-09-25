#!/usr/bin/env python3
"""
MM Lockmaster Shop - MS SQL Server Setup Script
This script helps set up the database and test the connection
"""

import pyodbc
import sys
from config import config

def test_connection():
    """Test database connection"""
    print("🔍 Testing MS SQL Server connection...")
    try:
        conn = pyodbc.connect(config.DATABASE_URL)
        print("✅ Database connection successful!")
        
        # Test basic query
        cursor = conn.cursor()
        cursor.execute("SELECT @@VERSION")
        version = cursor.fetchone()[0]
        print(f"📊 SQL Server Version: {version[:50]}...")
        
        conn.close()
        return True
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return False

def create_database():
    """Create database if it doesn't exist"""
    print("🗄️ Creating database...")
    try:
        # Connect to master database first
        master_conn_str = config.DATABASE_URL.replace(f"DATABASE={config.DB_NAME}", "DATABASE=master")
        conn = pyodbc.connect(master_conn_str)
        cursor = conn.cursor()
        
        # Check if database exists
        cursor.execute(f"SELECT name FROM sys.databases WHERE name = '{config.DB_NAME}'")
        if not cursor.fetchone():
            cursor.execute(f"CREATE DATABASE {config.DB_NAME}")
            print(f"✅ Database '{config.DB_NAME}' created successfully!")
        else:
            print(f"ℹ️ Database '{config.DB_NAME}' already exists")
        
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"❌ Database creation failed: {e}")
        return False

def main():
    """Main setup function"""
    print("=" * 50)
    print("   MM Lockmaster Shop - MS SQL Server Setup")
    print("=" * 50)
    print()
    
    print("📋 Configuration:")
    print(f"   Server: {config.DB_SERVER}")
    print(f"   Database: {config.DB_NAME}")
    print(f"   Username: {config.DB_USERNAME}")
    print(f"   Driver: {config.DB_DRIVER}")
    print()
    
    # Test connection
    if not test_connection():
        print("\n❌ Setup failed: Cannot connect to SQL Server")
        print("\n🔧 Troubleshooting:")
        print("   1. Ensure SQL Server is running")
        print("   2. Check your credentials in config.py")
        print("   3. Install ODBC Driver 17 for SQL Server")
        print("   4. Enable SQL Server Authentication")
        sys.exit(1)
    
    # Create database
    if not create_database():
        print("\n❌ Setup failed: Cannot create database")
        sys.exit(1)
    
    print("\n🎉 Setup completed successfully!")
    print("\n📝 Next steps:")
    print("   1. Run: python backend/run.py")
    print("   2. Open: http://localhost:5000")
    print("   3. Admin login: admin / lockmaster2024")

if __name__ == "__main__":
    main()
