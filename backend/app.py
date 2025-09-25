from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
import pyodbc
import os
from datetime import datetime
import uuid
from config import config

app = Flask(__name__)
CORS(app)

# MS SQL Server Database configuration
CONNECTION_STRING = config.DATABASE_URL

def init_db():
    """Initialize the database with required tables"""
    try:
        conn = pyodbc.connect(CONNECTION_STRING)
        cursor = conn.cursor()
        
        # Users table
        cursor.execute('''
            IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='users' AND xtype='U')
            CREATE TABLE users (
                id INT IDENTITY(1,1) PRIMARY KEY,
                name NVARCHAR(100) NOT NULL,
                email NVARCHAR(120) UNIQUE NOT NULL,
                phone NVARCHAR(20) NOT NULL,
                password_hash NVARCHAR(255) NOT NULL,
                created_at DATETIME2 DEFAULT GETDATE()
            )
        ''')
        
        # User addresses table
        cursor.execute('''
            IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='user_addresses' AND xtype='U')
            CREATE TABLE user_addresses (
                id INT IDENTITY(1,1) PRIMARY KEY,
                user_id INT NOT NULL,
                name NVARCHAR(50) NOT NULL,
                address NVARCHAR(MAX) NOT NULL,
                created_at DATETIME2 DEFAULT GETDATE(),
                FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
            )
        ''')
        
        # Products table
        cursor.execute('''
            IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='products' AND xtype='U')
            CREATE TABLE products (
                id INT IDENTITY(1,1) PRIMARY KEY,
                name NVARCHAR(200) NOT NULL,
                description NVARCHAR(MAX),
                price DECIMAL(10,2) NOT NULL,
                category NVARCHAR(50) NOT NULL,
                image_url NVARCHAR(500),
                stock INT DEFAULT 0,
                created_at DATETIME2 DEFAULT GETDATE()
            )
        ''')
        
        # Orders table
        cursor.execute('''
            IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='orders' AND xtype='U')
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
            )
        ''')
        
        # Order items table
        cursor.execute('''
            IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='order_items' AND xtype='U')
            CREATE TABLE order_items (
                id INT IDENTITY(1,1) PRIMARY KEY,
                order_id INT NOT NULL,
                product_id INT NOT NULL,
                product_name NVARCHAR(200) NOT NULL,
                product_price DECIMAL(10,2) NOT NULL,
                quantity INT NOT NULL,
                FOREIGN KEY (order_id) REFERENCES orders (id) ON DELETE CASCADE,
                FOREIGN KEY (product_id) REFERENCES products (id) ON DELETE CASCADE
            )
        ''')
        
        # Admin users table
        cursor.execute('''
            IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='admin_users' AND xtype='U')
            CREATE TABLE admin_users (
                id INT IDENTITY(1,1) PRIMARY KEY,
                username NVARCHAR(50) UNIQUE NOT NULL,
                password_hash NVARCHAR(255) NOT NULL,
                created_at DATETIME2 DEFAULT GETDATE()
            )
        ''')
        
        # Insert default admin user
        admin_password = generate_password_hash(config.DEFAULT_ADMIN_PASSWORD)
        cursor.execute('''
            IF NOT EXISTS (SELECT 1 FROM admin_users WHERE username = 'admin')
            INSERT INTO admin_users (username, password_hash) 
            VALUES (?, ?)
        ''', ('admin', admin_password))
        
        # Insert sample products
        sample_products = [
            ('Car Key Programming Service', 'Professional car key programming for all makes and models', 2500.0, 'keys', 'images/services1.jpg', 10),
            ('High-Security Door Lock', 'Premium security lock with anti-pick technology', 4500.0, 'locks', 'images/services2.jpg', 5),
            ('Emergency Lockout Service', '24/7 emergency lockout assistance', 1500.0, 'services', 'images/services3.jpg', 999),
            ('Key Duplication Service', 'Precise key cutting and duplication', 800.0, 'keys', 'images/services4.jpg', 20),
            ('Lock Repair Kit', 'Professional lock repair tools and supplies', 1200.0, 'tools', 'images/services1.jpg', 8),
            ('Smart Lock Installation', 'Modern smart lock installation and setup', 8000.0, 'locks', 'images/services2.jpg', 3),
            ('Safe Opening Service', 'Professional safe opening and repair', 3000.0, 'services', 'images/services3.jpg', 999),
            ('Lock Picking Tools', 'Professional lock picking tool set', 2500.0, 'tools', 'images/services4.jpg', 6)
        ]
        
        for product in sample_products:
            cursor.execute('''
                IF NOT EXISTS (SELECT 1 FROM products WHERE name = ?)
                INSERT INTO products (name, description, price, category, image_url, stock) 
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (product[0], product[0], product[1], product[2], product[3], product[4], product[5]))
        
        conn.commit()
        conn.close()
        print("✅ MS SQL Server database initialized successfully!")
        
    except Exception as e:
        print(f"❌ Database initialization failed: {e}")
        raise

def get_db_connection():
    """Get database connection"""
    try:
        conn = pyodbc.connect(CONNECTION_STRING)
        return conn
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        raise

def row_to_dict(cursor, row):
    """Convert pyodbc row to dictionary"""
    columns = [column[0] for column in cursor.description]
    return dict(zip(columns, row))

# User Authentication Routes
@app.route('/api/auth/register', methods=['POST'])
def register():
    data = request.get_json()
    
    if not data or not all(k in data for k in ('name', 'email', 'phone', 'password')):
        return jsonify({'error': 'Missing required fields'}), 400
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        # Check if user already exists
        cursor.execute('SELECT id FROM users WHERE email = ?', (data['email'],))
        if cursor.fetchone():
            return jsonify({'error': 'User already exists'}), 400
        
        # Create new user
        password_hash = generate_password_hash(data['password'])
        cursor.execute('''
            INSERT INTO users (name, email, phone, password_hash) 
            OUTPUT INSERTED.id
            VALUES (?, ?, ?, ?)
        ''', (data['name'], data['email'], data['phone'], password_hash))
        
        user_id = cursor.fetchone()[0]
        conn.commit()
        
        return jsonify({
            'message': 'User registered successfully',
            'user_id': user_id
        }), 201
        
    except Exception as e:
        conn.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        conn.close()

@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    
    if not data or not all(k in data for k in ('email', 'password')):
        return jsonify({'error': 'Missing email or password'}), 400
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('SELECT * FROM users WHERE email = ?', (data['email'],))
        user_row = cursor.fetchone()
        
        if not user_row:
            return jsonify({'error': 'Invalid credentials'}), 401
        
        user = row_to_dict(cursor, user_row)
        
        if not check_password_hash(user['password_hash'], data['password']):
            return jsonify({'error': 'Invalid credentials'}), 401
        
        return jsonify({
            'message': 'Login successful',
            'user': {
                'id': user['id'],
                'name': user['name'],
                'email': user['email'],
                'phone': user['phone']
            }
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        conn.close()

@app.route('/api/auth/admin/login', methods=['POST'])
def admin_login():
    data = request.get_json()
    
    if not data or not all(k in data for k in ('username', 'password')):
        return jsonify({'error': 'Missing username or password'}), 400
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('SELECT * FROM admin_users WHERE username = ?', (data['username'],))
        admin_row = cursor.fetchone()
        
        if not admin_row:
            return jsonify({'error': 'Invalid admin credentials'}), 401
        
        admin = row_to_dict(cursor, admin_row)
        
        if not check_password_hash(admin['password_hash'], data['password']):
            return jsonify({'error': 'Invalid admin credentials'}), 401
        
        return jsonify({
            'message': 'Admin login successful',
            'admin': {
                'id': admin['id'],
                'username': admin['username']
            }
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        conn.close()

# User Profile Routes
@app.route('/api/user/<int:user_id>/profile', methods=['GET'])
def get_user_profile(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    
    if not user:
        conn.close()
        return jsonify({'error': 'User not found'}), 404
    
    # Get user addresses
    cursor.execute('SELECT * FROM user_addresses WHERE user_id = ?', (user_id,))
    addresses = [dict(row) for row in cursor.fetchall()]
    
    conn.close()
    
    return jsonify({
        'user': dict(user),
        'addresses': addresses
    })

@app.route('/api/user/<int:user_id>/profile', methods=['PUT'])
def update_user_profile(user_id):
    data = request.get_json()
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    
    if not user:
        conn.close()
        return jsonify({'error': 'User not found'}), 404
    
    # Update user profile
    cursor.execute('''
        UPDATE users 
        SET name = ?, email = ?, phone = ? 
        WHERE id = ?
    ''', (data.get('name', user['name']), 
          data.get('email', user['email']), 
          data.get('phone', user['phone']), 
          user_id))
    
    conn.commit()
    conn.close()
    
    return jsonify({'message': 'Profile updated successfully'})

@app.route('/api/user/<int:user_id>/addresses', methods=['POST'])
def add_user_address(user_id):
    data = request.get_json()
    
    if not data or not all(k in data for k in ('name', 'address')):
        return jsonify({'error': 'Missing required fields'}), 400
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO user_addresses (user_id, name, address) 
        VALUES (?, ?, ?)
    ''', (user_id, data['name'], data['address']))
    
    conn.commit()
    conn.close()
    
    return jsonify({'message': 'Address added successfully'}), 201

@app.route('/api/user/<int:user_id>/addresses/<int:address_id>', methods=['DELETE'])
def delete_user_address(user_id, address_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        DELETE FROM user_addresses 
        WHERE id = ? AND user_id = ?
    ''', (address_id, user_id))
    
    if cursor.rowcount == 0:
        conn.close()
        return jsonify({'error': 'Address not found'}), 404
    
    conn.commit()
    conn.close()
    
    return jsonify({'message': 'Address deleted successfully'})

# Product Routes
@app.route('/api/products', methods=['GET'])
def get_products():
    category = request.args.get('category', 'all')
    search = request.args.get('search', '')
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 8))
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        # Build WHERE clause
        where_conditions = []
        params = []
        
        if category != 'all':
            where_conditions.append('category = ?')
            params.append(category)
        
        if search:
            where_conditions.append('(name LIKE ? OR description LIKE ?)')
            params.extend([f'%{search}%', f'%{search}%'])
        
        where_clause = ' AND '.join(where_conditions) if where_conditions else '1=1'
        
        # Get total count
        count_query = f'SELECT COUNT(*) FROM products WHERE {where_clause}'
        cursor.execute(count_query, params)
        total = cursor.fetchone()[0]
        
        # Get paginated results
        offset = (page - 1) * per_page
        query = f'''
            SELECT * FROM products 
            WHERE {where_clause}
            ORDER BY created_at DESC 
            OFFSET ? ROWS FETCH NEXT ? ROWS ONLY
        '''
        params.extend([offset, per_page])
        
        cursor.execute(query, params)
        products = [row_to_dict(cursor, row) for row in cursor.fetchall()]
        
        return jsonify({
            'products': products,
            'total': total,
            'page': page,
            'per_page': per_page,
            'total_pages': (total + per_page - 1) // per_page
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        conn.close()

@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM products WHERE id = ?', (product_id,))
    product = cursor.fetchone()
    
    if not product:
        conn.close()
        return jsonify({'error': 'Product not found'}), 404
    
    conn.close()
    return jsonify(dict(product))

# Order Routes
@app.route('/api/orders', methods=['POST'])
def create_order():
    data = request.get_json()
    
    if not data or not all(k in data for k in ('customer_name', 'customer_phone', 'customer_address', 'items', 'payment_method')):
        return jsonify({'error': 'Missing required fields'}), 400
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        # Calculate total
        total = sum(item['price'] * item['quantity'] for item in data['items'])
        
        # Create order
        cursor.execute('''
            INSERT INTO orders (user_id, customer_name, customer_phone, customer_email, 
                              customer_address, total_amount, payment_method, payment_proof, order_notes)
            OUTPUT INSERTED.id
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (data.get('user_id'), data['customer_name'], data['customer_phone'], 
              data.get('customer_email'), data['customer_address'], total, 
              data['payment_method'], data.get('payment_proof'), data.get('order_notes')))
        
        order_id = cursor.fetchone()[0]
        
        # Add order items
        for item in data['items']:
            cursor.execute('''
                INSERT INTO order_items (order_id, product_id, product_name, product_price, quantity)
                VALUES (?, ?, ?, ?, ?)
            ''', (order_id, item['id'], item['name'], item['price'], item['quantity']))
        
        conn.commit()
        
        return jsonify({
            'message': 'Order created successfully',
            'order_id': order_id
        }), 201
        
    except Exception as e:
        conn.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        conn.close()

@app.route('/api/orders', methods=['GET'])
def get_orders():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            SELECT o.*, u.name as user_name, u.email as user_email
            FROM orders o
            LEFT JOIN users u ON o.user_id = u.id
            ORDER BY o.created_at DESC
        ''')
        orders = [row_to_dict(cursor, row) for row in cursor.fetchall()]
        
        # Get order items for each order
        for order in orders:
            cursor.execute('''
                SELECT * FROM order_items WHERE order_id = ?
            ''', (order['id'],))
            order['items'] = [row_to_dict(cursor, row) for row in cursor.fetchall()]
        
        return jsonify(orders)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        conn.close()

@app.route('/api/orders/<int:order_id>/status', methods=['PUT'])
def update_order_status(order_id):
    data = request.get_json()
    
    if not data or 'status' not in data:
        return jsonify({'error': 'Status is required'}), 400
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        UPDATE orders SET status = ? WHERE id = ?
    ''', (data['status'], order_id))
    
    if cursor.rowcount == 0:
        conn.close()
        return jsonify({'error': 'Order not found'}), 404
    
    conn.commit()
    conn.close()
    
    return jsonify({'message': 'Order status updated successfully'})

@app.route('/api/orders/<int:order_id>', methods=['DELETE'])
def delete_order(order_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Delete order items first
    cursor.execute('DELETE FROM order_items WHERE order_id = ?', (order_id,))
    
    # Delete order
    cursor.execute('DELETE FROM orders WHERE id = ?', (order_id,))
    
    if cursor.rowcount == 0:
        conn.close()
        return jsonify({'error': 'Order not found'}), 404
    
    conn.commit()
    conn.close()
    
    return jsonify({'message': 'Order deleted successfully'})

# Admin Product Management Routes
@app.route('/api/admin/products', methods=['POST'])
def create_product():
    data = request.get_json()
    
    if not data or not all(k in data for k in ('name', 'price', 'category')):
        return jsonify({'error': 'Missing required fields'}), 400
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO products (name, description, price, category, image_url, stock)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (data['name'], data.get('description', ''), data['price'], 
          data['category'], data.get('image_url', ''), data.get('stock', 0)))
    
    product_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return jsonify({
        'message': 'Product created successfully',
        'product_id': product_id
    }), 201

@app.route('/api/admin/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    data = request.get_json()
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM products WHERE id = ?', (product_id,))
    product = cursor.fetchone()
    
    if not product:
        conn.close()
        return jsonify({'error': 'Product not found'}), 404
    
    cursor.execute('''
        UPDATE products 
        SET name = ?, description = ?, price = ?, category = ?, image_url = ?, stock = ?
        WHERE id = ?
    ''', (data.get('name', product['name']),
          data.get('description', product['description']),
          data.get('price', product['price']),
          data.get('category', product['category']),
          data.get('image_url', product['image_url']),
          data.get('stock', product['stock']),
          product_id))
    
    conn.commit()
    conn.close()
    
    return jsonify({'message': 'Product updated successfully'})

@app.route('/api/admin/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('DELETE FROM products WHERE id = ?', (product_id,))
    
    if cursor.rowcount == 0:
        conn.close()
        return jsonify({'error': 'Product not found'}), 404
    
    conn.commit()
    conn.close()
    
    return jsonify({'message': 'Product deleted successfully'})

# Statistics Routes
@app.route('/api/admin/stats', methods=['GET'])
def get_admin_stats():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        # Total orders
        cursor.execute('SELECT COUNT(*) FROM orders')
        total_orders = cursor.fetchone()[0]
        
        # Completed orders
        cursor.execute('SELECT COUNT(*) FROM orders WHERE status = ?', ('completed',))
        completed_orders = cursor.fetchone()[0]
        
        # Pending orders
        cursor.execute('SELECT COUNT(*) FROM orders WHERE status = ?', ('pending',))
        pending_orders = cursor.fetchone()[0]
        
        # Total revenue
        cursor.execute('SELECT ISNULL(SUM(total_amount), 0) FROM orders WHERE status = ?', ('completed',))
        total_revenue = cursor.fetchone()[0]
        
        # Total users
        cursor.execute('SELECT COUNT(*) FROM users')
        total_users = cursor.fetchone()[0]
        
        return jsonify({
            'total_orders': total_orders,
            'completed_orders': completed_orders,
            'pending_orders': pending_orders,
            'total_revenue': float(total_revenue),
            'total_users': total_users
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        conn.close()

# User Management Routes
@app.route('/api/admin/users', methods=['GET'])
def get_all_users():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT u.*, COUNT(o.id) as order_count
        FROM users u
        LEFT JOIN orders o ON u.id = o.user_id
        GROUP BY u.id
        ORDER BY u.created_at DESC
    ''')
    users = [dict(row) for row in cursor.fetchall()]
    
    # Get address count for each user
    for user in users:
        cursor.execute('SELECT COUNT(*) FROM user_addresses WHERE user_id = ?', (user['id'],))
        user['address_count'] = cursor.fetchone()[0]
    
    conn.close()
    return jsonify(users)

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)


