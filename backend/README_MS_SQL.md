# MM Lockmaster Shop Backend - MS SQL Server

A Python Flask backend API for the MM Lockmaster e-commerce shop system using Microsoft SQL Server.

## Prerequisites

### 1. Microsoft SQL Server

- **SQL Server 2017 or later** (Express, Standard, or Enterprise)
- **SQL Server Management Studio (SSMS)** for database management
- **ODBC Driver 17 for SQL Server** installed

### 2. Python Environment

- Python 3.8 or later
- pip package manager

## Installation

### 1. Install Python Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2. Install ODBC Driver for SQL Server

**Windows:**

- Download and install "Microsoft ODBC Driver 17 for SQL Server" from Microsoft's website
- Or install via chocolatey: `choco install sqlserver-odbc`

**Linux (Ubuntu/Debian):**

```bash
curl https://packages.microsoft.com/keys/microsoft.asc | apt-key add -
curl https://packages.microsoft.com/config/ubuntu/20.04/prod.list > /etc/apt/sources.list.d/mssql-release.list
apt-get update
ACCEPT_EULA=Y apt-get install -y msodbcsql17
```

**macOS:**

```bash
brew tap microsoft/mssql-release https://github.com/Microsoft/homebrew-mssql-release
brew update
HOMEBREW_NO_ENV_FILTERING=1 ACCEPT_EULA=Y brew install msodbcsql17 mssql-tools
```

### 3. SQL Server Setup

1. **Start SQL Server Service**
2. **Enable SQL Server Authentication** (Mixed Mode)
3. **Create Database:**
   ```sql
   CREATE DATABASE lockmaster_shop;
   ```
4. **Create SQL Server Login:**
   ```sql
   CREATE LOGIN lockmaster_user WITH PASSWORD = 'YourPassword123!';
   USE lockmaster_shop;
   CREATE USER lockmaster_user FOR LOGIN lockmaster_user;
   ALTER ROLE db_owner ADD MEMBER lockmaster_user;
   ```

## Configuration

### Environment Variables

Create a `.env` file in the backend directory:

```env
# Database Configuration
DB_SERVER=localhost
DB_NAME=lockmaster_shop
DB_USERNAME=lockmaster_user
DB_PASSWORD=YourPassword123!
DB_DRIVER={ODBC Driver 17 for SQL Server}

# Application Configuration
SECRET_KEY=your-secret-key-here
DEBUG=True
```

### Alternative: Direct Configuration

Edit `backend/config.py` to set your database credentials:

```python
class Config:
    DB_SERVER = 'localhost'
    DB_NAME = 'lockmaster_shop'
    DB_USERNAME = 'lockmaster_user'
    DB_PASSWORD = 'YourPassword123!'
    DB_DRIVER = '{ODBC Driver 17 for SQL Server}'
```

## Running the Application

### 1. Start the Backend Server

```bash
cd backend
python run.py
```

### 2. Verify Installation

- Server runs at: `http://localhost:5000`
- API endpoints available at: `http://localhost:5000/api`
- Check database connection in console output

## Database Schema

The application automatically creates the following tables:

### Users Table

```sql
CREATE TABLE users (
    id INT IDENTITY(1,1) PRIMARY KEY,
    name NVARCHAR(100) NOT NULL,
    email NVARCHAR(120) UNIQUE NOT NULL,
    phone NVARCHAR(20) NOT NULL,
    password_hash NVARCHAR(255) NOT NULL,
    created_at DATETIME2 DEFAULT GETDATE()
);
```

### Products Table

```sql
CREATE TABLE products (
    id INT IDENTITY(1,1) PRIMARY KEY,
    name NVARCHAR(200) NOT NULL,
    description NVARCHAR(MAX),
    price DECIMAL(10,2) NOT NULL,
    category NVARCHAR(50) NOT NULL,
    image_url NVARCHAR(500),
    stock INT DEFAULT 0,
    created_at DATETIME2 DEFAULT GETDATE()
);
```

### Orders Table

```sql
CREATE TABLE orders (
    id INT IDENTITY(1,1) PRIMARY KEY,
    user_id INT,
    customer_name NVARCHAR(100) NOT NULL,
    customer_phone NVARCHAR(20) NOT NULL,
    customer_email NVARCHAR(120),
    customer_address NVARCHAR(MAX) NOT NULL,
    total_amount DECIMAL(10,2) NOT NULL,
    payment_method NVARCHAR(50) NOT NULL,
    payment_proof NVARCHAR(500),
    order_notes NVARCHAR(MAX),
    status NVARCHAR(20) DEFAULT 'pending',
    created_at DATETIME2 DEFAULT GETDATE(),
    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE SET NULL
);
```

### Order Items Table

```sql
CREATE TABLE order_items (
    id INT IDENTITY(1,1) PRIMARY KEY,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    product_name NVARCHAR(200) NOT NULL,
    product_price DECIMAL(10,2) NOT NULL,
    quantity INT NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders (id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products (id) ON DELETE CASCADE
);
```

### User Addresses Table

```sql
CREATE TABLE user_addresses (
    id INT IDENTITY(1,1) PRIMARY KEY,
    user_id INT NOT NULL,
    name NVARCHAR(50) NOT NULL,
    address NVARCHAR(MAX) NOT NULL,
    created_at DATETIME2 DEFAULT GETDATE(),
    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
);
```

### Admin Users Table

```sql
CREATE TABLE admin_users (
    id INT IDENTITY(1,1) PRIMARY KEY,
    username NVARCHAR(50) UNIQUE NOT NULL,
    password_hash NVARCHAR(255) NOT NULL,
    created_at DATETIME2 DEFAULT GETDATE()
);
```

## Default Credentials

- **Admin Username:** `admin`
- **Admin Password:** `lockmaster2024`

## Sample Data

The system automatically creates sample products:

- Car Key Programming Service (Rs. 2,500)
- High-Security Door Lock (Rs. 4,500)
- Emergency Lockout Service (Rs. 1,500)
- Key Duplication Service (Rs. 800)
- Lock Repair Kit (Rs. 1,200)
- Smart Lock Installation (Rs. 8,000)
- Safe Opening Service (Rs. 3,000)
- Lock Picking Tools (Rs. 2,500)

## Troubleshooting

### Common Issues

1. **ODBC Driver Not Found**

   - Install "Microsoft ODBC Driver 17 for SQL Server"
   - Verify installation: `odbcinst -q -d`

2. **Connection Failed**

   - Check SQL Server is running
   - Verify credentials in `.env` file
   - Ensure SQL Server Authentication is enabled
   - Check firewall settings

3. **Database Access Denied**

   - Verify user has `db_owner` role
   - Check SQL Server login permissions

4. **Port Issues**
   - Default SQL Server port: 1433
   - Ensure port is open in firewall

### Testing Connection

Test your database connection:

```python
import pyodbc

conn_str = "DRIVER={ODBC Driver 17 for SQL Server};SERVER=localhost;DATABASE=lockmaster_shop;UID=lockmaster_user;PWD=YourPassword123!"
try:
    conn = pyodbc.connect(conn_str)
    print("✅ Database connection successful!")
    conn.close()
except Exception as e:
    print(f"❌ Database connection failed: {e}")
```

## Production Deployment

For production deployment:

1. **Use Environment Variables** for sensitive data
2. **Set DEBUG=False** in production
3. **Use Connection Pooling** for better performance
4. **Enable SSL** for database connections
5. **Regular Database Backups**
6. **Monitor Performance** and logs

## API Endpoints

All API endpoints remain the same as documented in the main README.md file.

## Support

For issues related to:

- **SQL Server:** Check Microsoft SQL Server documentation
- **ODBC Driver:** Check Microsoft ODBC documentation
- **Python/pyodbc:** Check pyodbc documentation
- **Application:** Check the main README.md file
