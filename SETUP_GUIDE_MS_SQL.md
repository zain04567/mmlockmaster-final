# MM Lockmaster Shop - Complete Setup Guide (MS SQL Server)

This guide will help you set up the complete MM Lockmaster e-commerce system with Microsoft SQL Server backend.

## 🎯 What You'll Get

- **Frontend**: Responsive HTML/CSS/JavaScript shop with user authentication
- **Backend**: Python Flask API with MS SQL Server database
- **Admin Panel**: Complete admin dashboard for managing orders and products
- **Features**: User registration, product catalog, shopping cart, order management

## 📋 Prerequisites

### Required Software

1. **Microsoft SQL Server 2017+** (Express, Standard, or Enterprise)
2. **Python 3.8+** with pip
3. **Web Browser** (Chrome, Firefox, Safari, Edge)
4. **Text Editor** (VS Code, Sublime Text, etc.)

### Optional but Recommended

- **SQL Server Management Studio (SSMS)** for database management
- **Git** for version control

## 🚀 Quick Start (5 Minutes)

### Step 1: Download and Extract

1. Download the project files
2. Extract to a folder (e.g., `C:\lockmaster-shop\`)

### Step 2: Install Python Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### Step 3: Configure Database

1. **Start SQL Server** (ensure it's running)
2. **Enable SQL Server Authentication** (Mixed Mode)
3. **Create a database user:**
   ```sql
   CREATE LOGIN lockmaster_user WITH PASSWORD = 'YourPassword123!';
   CREATE DATABASE lockmaster_shop;
   USE lockmaster_shop;
   CREATE USER lockmaster_user FOR LOGIN lockmaster_user;
   ALTER ROLE db_owner ADD MEMBER lockmaster_user;
   ```

### Step 4: Update Configuration

Edit `backend/config.py`:

```python
class Config:
    DB_SERVER = 'localhost'  # or your SQL Server instance
    DB_NAME = 'lockmaster_shop'
    DB_USERNAME = 'lockmaster_user'
    DB_PASSWORD = 'YourPassword123!'
    DB_DRIVER = '{ODBC Driver 17 for SQL Server}'
```

### Step 5: Test Setup

```bash
python setup_mssql.py
```

### Step 6: Start the Application

```bash
python backend/run.py
```

### Step 7: Access the Application

- **Main Website**: `http://localhost:5000` (or open `index.html`)
- **Shop**: `http://localhost:5000` (or open `shop.html`)
- **Admin Panel**: `http://localhost:5000` (or open `admin.html`)

## 🔧 Detailed Setup

### 1. SQL Server Installation

#### Windows

1. Download SQL Server from Microsoft's website
2. Run installer and select "Basic" installation
3. Choose "Mixed Mode Authentication"
4. Set a strong password for the 'sa' account
5. Complete installation

#### Linux (Ubuntu/Debian)

```bash
# Import Microsoft repository key
curl https://packages.microsoft.com/keys/microsoft.asc | apt-key add -

# Add Microsoft repository
curl https://packages.microsoft.com/config/ubuntu/20.04/prod.list > /etc/apt/sources.list.d/mssql-release.list

# Update package list
apt-get update

# Install SQL Server
ACCEPT_EULA=Y apt-get install -y mssql-server

# Configure SQL Server
/opt/mssql/bin/mssql-conf setup

# Install ODBC Driver
ACCEPT_EULA=Y apt-get install -y msodbcsql17
```

#### macOS

```bash
# Install using Homebrew
brew tap microsoft/mssql-release https://github.com/Microsoft/homebrew-mssql-release
brew update
HOMEBREW_NO_ENV_FILTERING=1 ACCEPT_EULA=Y brew install mssql-server
HOMEBREW_NO_ENV_FILTERING=1 ACCEPT_EULA=Y brew install msodbcsql17 mssql-tools
```

### 2. Python Environment Setup

#### Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv lockmaster-env
lockmaster-env\Scripts\activate

# Linux/macOS
python3 -m venv lockmaster-env
source lockmaster-env/bin/activate
```

#### Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 3. Database Configuration

#### Option A: Using SQL Server Management Studio

1. Open SSMS
2. Connect to your SQL Server instance
3. Right-click "Databases" → "New Database"
4. Name: `lockmaster_shop`
5. Create a new login:
   - Security → Logins → New Login
   - Login name: `lockmaster_user`
   - Password: `YourPassword123!`
   - Server roles: `sysadmin` (for development)
   - User mapping: Map to `lockmaster_shop` database with `db_owner` role

#### Option B: Using SQL Command Line

```sql
-- Connect to SQL Server as administrator
sqlcmd -S localhost -E

-- Create database
CREATE DATABASE lockmaster_shop;
GO

-- Create login
CREATE LOGIN lockmaster_user WITH PASSWORD = 'YourPassword123!';
GO

-- Use the database
USE lockmaster_shop;
GO

-- Create user and assign permissions
CREATE USER lockmaster_user FOR LOGIN lockmaster_user;
GO
ALTER ROLE db_owner ADD MEMBER lockmaster_user;
GO
```

### 4. Application Configuration

#### Environment Variables (Recommended)

Create `backend/.env`:

```env
DB_SERVER=localhost
DB_NAME=lockmaster_shop
DB_USERNAME=lockmaster_user
DB_PASSWORD=YourPassword123!
DB_DRIVER={ODBC Driver 17 for SQL Server}
SECRET_KEY=your-secret-key-here
DEBUG=True
```

#### Direct Configuration

Edit `backend/config.py`:

```python
class Config:
    DB_SERVER = 'localhost'  # Your SQL Server instance
    DB_NAME = 'lockmaster_shop'
    DB_USERNAME = 'lockmaster_user'
    DB_PASSWORD = 'YourPassword123!'
    DB_DRIVER = '{ODBC Driver 17 for SQL Server}'
    SECRET_KEY = 'your-secret-key-here'
    DEBUG = True
```

## 🧪 Testing the Setup

### 1. Test Database Connection

```bash
python setup_mssql.py
```

Expected output:

```
✅ Database connection successful!
📊 SQL Server Version: Microsoft SQL Server 2019...
✅ Database 'lockmaster_shop' created successfully!
🎉 Setup completed successfully!
```

### 2. Test Backend API

```bash
python backend/run.py
```

Expected output:

```
🔧 Initializing MM Lockmaster Shop Database...
✅ MS SQL Server database initialized successfully!
🚀 Starting MM Lockmaster Shop Backend Server...
📡 Server running at: http://localhost:5000
```

### 3. Test Frontend

1. Open `index.html` in your browser
2. Click "Shop" to access the shop
3. Try registering a new user
4. Browse products and add to cart
5. Test the admin panel (admin/lockmaster2024)

## 🎮 Using the Application

### For Customers

1. **Browse Products**: View all available locksmith services
2. **Register/Login**: Create account or login
3. **Add to Cart**: Select products and quantities
4. **Checkout**: Provide delivery details and payment proof
5. **Track Orders**: View order status

### For Administrators

1. **Login**: Use admin/lockmaster2024
2. **Manage Orders**: View, update status, delete orders
3. **Manage Products**: Add, edit, delete products
4. **View Statistics**: Order counts, revenue, user data
5. **Customer Management**: View user profiles and addresses

## 🔧 Troubleshooting

### Common Issues

#### 1. "ODBC Driver not found"

**Solution:**

- Install "Microsoft ODBC Driver 17 for SQL Server"
- Windows: Download from Microsoft website
- Linux: `ACCEPT_EULA=Y apt-get install msodbcsql17`
- macOS: `brew install msodbcsql17`

#### 2. "Login failed for user"

**Solution:**

- Check username/password in config.py
- Ensure SQL Server Authentication is enabled
- Verify user has proper permissions

#### 3. "Cannot connect to server"

**Solution:**

- Ensure SQL Server is running
- Check server name/instance
- Verify firewall settings (port 1433)

#### 4. "Database does not exist"

**Solution:**

- Run the setup script: `python setup_mssql.py`
- Or manually create database in SSMS

#### 5. "Permission denied"

**Solution:**

- Grant `db_owner` role to your user
- Or use `sa` account for development

### Getting Help

1. **Check Logs**: Look at console output for error messages
2. **Test Connection**: Run `python setup_mssql.py`
3. **Verify SQL Server**: Ensure service is running
4. **Check Credentials**: Verify database credentials

## 🚀 Production Deployment

### Security Considerations

1. **Change Default Passwords**: Update admin and database passwords
2. **Use Environment Variables**: Don't hardcode credentials
3. **Enable SSL**: Use HTTPS for production
4. **Database Security**: Use least privilege principle
5. **Regular Backups**: Set up automated database backups

### Performance Optimization

1. **Connection Pooling**: Implement database connection pooling
2. **Indexing**: Add appropriate database indexes
3. **Caching**: Implement Redis or similar for caching
4. **Load Balancing**: Use multiple application instances

### Monitoring

1. **Application Logs**: Monitor Flask application logs
2. **Database Performance**: Use SQL Server monitoring tools
3. **Error Tracking**: Implement error tracking (Sentry, etc.)
4. **Uptime Monitoring**: Monitor application availability

## 📚 Additional Resources

- [SQL Server Documentation](https://docs.microsoft.com/en-us/sql/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [pyodbc Documentation](https://github.com/mkleehammer/pyodbc)
- [Bootstrap Documentation](https://getbootstrap.com/)

## 🆘 Support

If you encounter issues:

1. Check this troubleshooting guide
2. Review the console output for errors
3. Verify all prerequisites are installed
4. Test database connection separately

---

**🎉 Congratulations!** You now have a fully functional e-commerce system for MM Lockmaster with MS SQL Server backend!
