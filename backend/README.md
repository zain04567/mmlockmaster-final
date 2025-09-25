# MM Lockmaster Shop Backend

A Python Flask backend API for the MM Lockmaster e-commerce shop system.

## Features

- **User Authentication**: Registration, login, and profile management
- **Product Management**: CRUD operations for products with categories
- **Order Management**: Order creation, status updates, and tracking
- **Admin Panel**: Complete admin functionality for managing orders and products
- **User Addresses**: Save and manage multiple delivery addresses
- **Statistics**: Admin dashboard with order and revenue statistics

## Database Schema

### Users Table
- `id`: Primary key
- `name`: User's full name
- `email`: Unique email address
- `phone`: Phone number
- `password_hash`: Hashed password
- `created_at`: Registration timestamp

### User Addresses Table
- `id`: Primary key
- `user_id`: Foreign key to users table
- `name`: Address name (e.g., "Home", "Office")
- `address`: Full address text
- `created_at`: Creation timestamp

### Products Table
- `id`: Primary key
- `name`: Product name
- `description`: Product description
- `price`: Product price
- `category`: Product category (keys, locks, tools, services)
- `image_url`: Product image URL
- `stock`: Available stock quantity
- `created_at`: Creation timestamp

### Orders Table
- `id`: Primary key
- `user_id`: Foreign key to users table (optional for guest orders)
- `customer_name`: Customer name
- `customer_phone`: Customer phone
- `customer_email`: Customer email
- `customer_address`: Delivery address
- `total_amount`: Order total
- `payment_method`: Payment method used
- `payment_proof`: Payment proof file name
- `order_notes`: Additional order notes
- `status`: Order status (pending, confirmed, processing, completed, cancelled)
- `created_at`: Order timestamp

### Order Items Table
- `id`: Primary key
- `order_id`: Foreign key to orders table
- `product_id`: Foreign key to products table
- `product_name`: Product name at time of order
- `product_price`: Product price at time of order
- `quantity`: Quantity ordered

### Admin Users Table
- `id`: Primary key
- `username`: Admin username
- `password_hash`: Hashed password
- `created_at`: Creation timestamp

## API Endpoints

### Authentication
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `POST /api/auth/admin/login` - Admin login

### User Profile
- `GET /api/user/<user_id>/profile` - Get user profile and addresses
- `PUT /api/user/<user_id>/profile` - Update user profile
- `POST /api/user/<user_id>/addresses` - Add user address
- `DELETE /api/user/<user_id>/addresses/<address_id>` - Delete user address

### Products
- `GET /api/products` - Get products (with filtering and pagination)
- `GET /api/products/<product_id>` - Get single product

### Orders
- `POST /api/orders` - Create new order
- `GET /api/orders` - Get all orders (admin)
- `PUT /api/orders/<order_id>/status` - Update order status
- `DELETE /api/orders/<order_id>` - Delete order

### Admin Product Management
- `POST /api/admin/products` - Create product
- `PUT /api/admin/products/<product_id>` - Update product
- `DELETE /api/admin/products/<product_id>` - Delete product

### Admin Statistics
- `GET /api/admin/stats` - Get admin dashboard statistics

### User Management
- `GET /api/admin/users` - Get all users (admin)

## Installation

1. **Install Python Dependencies**:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Run the Server**:
   ```bash
   python run.py
   ```

3. **Access the API**:
   - Server runs at: `http://localhost:5000`
   - API endpoints available at: `http://localhost:5000/api`

## Default Admin Credentials

- **Username**: `admin`
- **Password**: `lockmaster2024`

## Sample Data

The system automatically creates sample products on first run:
- Car Key Programming Service (Rs. 2,500)
- High-Security Door Lock (Rs. 4,500)
- Emergency Lockout Service (Rs. 1,500)
- Key Duplication Service (Rs. 800)
- Lock Repair Kit (Rs. 1,200)
- Smart Lock Installation (Rs. 8,000)
- Safe Opening Service (Rs. 3,000)
- Lock Picking Tools (Rs. 2,500)

## Database

The system uses SQLite database (`lockmaster_shop.db`) which is automatically created and initialized on first run.

## Security Features

- Password hashing using Werkzeug's security functions
- CORS enabled for frontend integration
- Input validation and error handling
- SQL injection protection through parameterized queries

## Development

To run in development mode:
```bash
python run.py
```

The server will run with debug mode enabled and auto-reload on code changes.

## Production Deployment

For production deployment:
1. Set `debug=False` in `app.run()`
2. Use a production WSGI server like Gunicorn
3. Set up proper database backup and security measures
4. Configure environment variables for sensitive data


