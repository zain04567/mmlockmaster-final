#!/usr/bin/env python3
"""
MM Lockmaster Shop Backend Server
Run this file to start the backend server
"""

from app import app, init_db

if __name__ == '__main__':
    print("🔧 Initializing MM Lockmaster Shop Database...")
    init_db()
    print("✅ Database initialized successfully!")
    print("🚀 Starting MM Lockmaster Shop Backend Server...")
    print("📡 Server running at: http://localhost:5000")
    print("📚 API Documentation available at: http://localhost:5000/api")
    print("🛑 Press Ctrl+C to stop the server")
    app.run(debug=True, host='0.0.0.0', port=5000)


