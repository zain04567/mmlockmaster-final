# MM Lockmaster - Complete E-commerce System

A comprehensive locksmith e-commerce platform with Python Flask backend and Microsoft SQL Server database.

## 🎯 Overview

MM Lockmaster is a complete e-commerce solution designed specifically for locksmith services. It features a responsive frontend, robust backend API, and comprehensive admin panel for managing orders, products, and customers.

## ✨ Features

### 🛒 **E-commerce Functionality**

- **Product Catalog**: Browse locksmith services and products
- **Shopping Cart**: Add/remove items with quantity management
- **User Authentication**: Registration, login, and profile management
- **Order Management**: Complete checkout process with payment proof upload
- **Guest Browsing**: View products without registration (login required for ordering)

### 👨‍💼 **Admin Panel**

- **Order Management**: View, update status, and manage all orders
- **Product Management**: Add, edit, and delete products
- **Customer Management**: View user profiles and addresses
- **Statistics Dashboard**: Real-time revenue, order counts, and analytics
- **User Management**: Complete customer database

### 🔧 **Technical Features**

- **Responsive Design**: Mobile-friendly interface
- **Real-time Updates**: Live cart and order status updates
- **Secure Authentication**: Password hashing and session management
- **Database Integration**: Microsoft SQL Server with full CRUD operations
- **API-First Design**: RESTful backend with comprehensive endpoints

## 🏗️ Architecture

### Frontend

- **HTML5/CSS3**: Modern, responsive design
- **Bootstrap 5**: Professional UI components
- **JavaScript**: Dynamic functionality and API integration
- **Mobile-First**: Optimized for all device sizes

### Backend

- **Python Flask**: Lightweight, scalable web framework
- **Microsoft SQL Server**: Enterprise-grade database
- **RESTful API**: 20+ endpoints for complete functionality
- **Security**: Password hashing, input validation, CORS protection

### Database

- **MS SQL Server**: High-performance relational database
- **Unicode Support**: Full international character support
- **Referential Integrity**: Foreign key constraints and cascade deletes
- **Optimized Queries**: Indexed tables for fast performance

## 🚀 Quick Start

### Prerequisites

- **Python 3.8+** with pip
- **Microsoft SQL Server 2017+** (Express, Standard, or Enterprise)
- **ODBC Driver 17 for SQL Server**
- **Web Browser** (Chrome, Firefox, Safari, Edge)

### 1. Clone/Download Project

```bash
git clone <repository-url>
cd mmlockmaster-final
```

### 2. Install Backend Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 3. Setup Database

1. **Start SQL Server** and ensure it's running
2. **Enable SQL Server Authentication** (Mixed Mode)
3. **Create database and user:**
   ```sql
   CREATE DATABASE lockmaster_shop;
   CREATE LOGIN lockmaster_user WITH PASSWORD = 'YourPassword123!';
   USE lockmaster_shop;
   CREATE USER lockmaster_user FOR LOGIN lockmaster_user;
   ALTER ROLE db_owner ADD MEMBER lockmaster_user;
   ```

### 4. Configure Application

Edit `backend/config.py` with your database credentials:

```python
class Config:
    DB_SERVER = 'localhost'  # Your SQL Server instance
    DB_NAME = 'lockmaster_shop'
    DB_USERNAME = 'lockmaster_user'
    DB_PASSWORD = 'YourPassword123!'
    DB_DRIVER = '{ODBC Driver 17 for SQL Server}'
```

### 5. Initialize Database

```bash
python setup_mssql.py
```

### 6. Start Backend Server

```bash
python backend/run.py
```

### 7. Access Application

- **Main Website**: Open `index.html` in browser
- **Shop**: Open `shop.html` in browser
- **Admin Panel**: Open `admin.html` in browser
- **API**: `http://localhost:5000/api`

## 📱 Pages & Features

### 🏠 **Main Website (index.html)**

- Professional locksmith landing page
- Service highlights and contact information
- Navigation to shop and admin panel
- Mobile-responsive design

### 🛒 **Shop (shop.html)**

- **Product Browsing**: View all locksmith services
- **Category Filtering**: Filter by keys, locks, tools, services
- **Search Functionality**: Find products by name or description
- **User Authentication**: Registration and login system
- **Shopping Cart**: Add/remove items with quantity control
- **Checkout Process**: Order placement with payment proof upload
- **Profile Management**: Save addresses and contact information

### 👨‍💼 **Admin Panel (admin.html)**

- **Dashboard**: Real-time statistics and analytics
- **Order Management**: View, update status, delete orders
- **Product Management**: Add, edit, delete products
- **Customer Management**: View user profiles and addresses
- **Statistics**: Revenue, order counts, user analytics

## 🗄️ Database Schema

### Core Tables

- **users**: User authentication and profiles
- **user_addresses**: Multiple delivery addresses per user
- **products**: Product catalog with categories and stock
- **orders**: Order management with customer details
- **order_items**: Individual items within orders
- **admin_users**: Admin authentication system

### Sample Data

- **8 Pre-loaded Products**: Car key programming, door locks, emergency services
- **Default Admin**: Username: `admin`, Password: `lockmaster2024`
- **Categories**: keys, locks, tools, services

## 🔌 API Endpoints

### Authentication

- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `POST /api/auth/admin/login` - Admin login

### Products

- `GET /api/products` - Get products (with filtering/pagination)
- `GET /api/products/<id>` - Get single product

### Orders

- `POST /api/orders` - Create new order
- `GET /api/orders` - Get all orders (admin)
- `PUT /api/orders/<id>/status` - Update order status
- `DELETE /api/orders/<id>` - Delete order

### User Management

- `GET /api/user/<id>/profile` - Get user profile
- `PUT /api/user/<id>/profile` - Update user profile
- `POST /api/user/<id>/addresses` - Add user address
- `DELETE /api/user/<id>/addresses/<id>` - Delete user address

### Admin Functions

- `POST /api/admin/products` - Create product
- `PUT /api/admin/products/<id>` - Update product
- `DELETE /api/admin/products/<id>` - Delete product
- `GET /api/admin/stats` - Get dashboard statistics
- `GET /api/admin/users` - Get all users

## 🛠️ Development

### Project Structure

```
mmlockmaster-final/
├── index.html              # Main landing page
├── shop.html               # E-commerce shop
├── admin.html              # Admin panel
├── style.css               # Main stylesheet
├── js/                     # JavaScript files
├── css/                    # CSS files
├── images/                 # Images and assets
├── backend/                # Python Flask backend
│   ├── app.py             # Main Flask application
│   ├── config.py          # Configuration management
│   ├── requirements.txt   # Python dependencies
│   ├── run.py             # Server startup script
│   └── integration.js     # Frontend-backend integration
├── setup_mssql.py         # Database setup script
├── start_backend.bat      # Windows startup script
├── start_backend.sh       # Linux/macOS startup script
└── README.md              # This file
```

### Configuration

- **Database**: Edit `backend/config.py`
- **Frontend**: Modify HTML/CSS/JS files
- **API**: Backend automatically serves frontend

### Testing

```bash
# Test database connection
python setup_mssql.py

# Test backend API
python backend/run.py

# Test frontend
# Open index.html, shop.html, admin.html in browser
```

## 🚀 Production Deployment

### Security Considerations

- Change default admin password
- Use environment variables for sensitive data
- Enable HTTPS/SSL
- Implement proper database security
- Regular security updates

### Performance Optimization

- Database indexing
- Connection pooling
- Caching implementation
- CDN for static assets
- Load balancing

### Monitoring

- Application logs
- Database performance monitoring
- Error tracking
- Uptime monitoring

## 📚 Documentation

- **Setup Guide**: `SETUP_GUIDE_MS_SQL.md` - Complete setup instructions
- **Backend Documentation**: `backend/README_MS_SQL.md` - Backend-specific guide
- **API Documentation**: Available at `http://localhost:5000/api`
- **Database Schema**: Detailed in `BACKEND_SUMMARY.md`

## 🔧 Troubleshooting

### Common Issues

1. **ODBC Driver Not Found**: Install "Microsoft ODBC Driver 17 for SQL Server"
2. **Database Connection Failed**: Check SQL Server is running and credentials
3. **Permission Denied**: Ensure user has `db_owner` role
4. **Port Issues**: Verify SQL Server port 1433 is open

### Getting Help

1. Check console output for error messages
2. Run `python setup_mssql.py` to test database connection
3. Verify all prerequisites are installed
4. Review the detailed setup guides

## 🎯 Default Credentials

- **Admin Username**: `admin`
- **Admin Password**: `lockmaster2024`

## 📄 License

This project is proprietary software for MM Lockmaster. All rights reserved.

## 🆘 Support

For technical support or questions:

1. Review the troubleshooting section
2. Check the detailed setup guides
3. Verify all prerequisites are met
4. Test database connection separately

---

**🎉 MM Lockmaster E-commerce System - Complete, Professional, Production-Ready!**
