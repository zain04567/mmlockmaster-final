/**
 * Frontend Integration Script for MM Lockmaster Shop
 * This script connects the frontend shop with the Python backend API
 */

// API Configuration
const API_BASE_URL = 'http://localhost:5000/api';

// API Helper Functions
class LockmasterAPI {
    static async request(endpoint, options = {}) {
        const url = `${API_BASE_URL}${endpoint}`;
        const config = {
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            },
            ...options
        };

        try {
            const response = await fetch(url, config);
            const data = await response.json();
            
            if (!response.ok) {
                throw new Error(data.error || 'API request failed');
            }
            
            return data;
        } catch (error) {
            console.error('API Error:', error);
            throw error;
        }
    }

    // Authentication
    static async register(userData) {
        return this.request('/auth/register', {
            method: 'POST',
            body: JSON.stringify(userData)
        });
    }

    static async login(credentials) {
        return this.request('/auth/login', {
            method: 'POST',
            body: JSON.stringify(credentials)
        });
    }

    static async adminLogin(credentials) {
        return this.request('/auth/admin/login', {
            method: 'POST',
            body: JSON.stringify(credentials)
        });
    }

    // Products
    static async getProducts(filters = {}) {
        const params = new URLSearchParams(filters);
        return this.request(`/products?${params}`);
    }

    static async getProduct(productId) {
        return this.request(`/products/${productId}`);
    }

    // Orders
    static async createOrder(orderData) {
        return this.request('/orders', {
            method: 'POST',
            body: JSON.stringify(orderData)
        });
    }

    static async getOrders() {
        return this.request('/orders');
    }

    static async updateOrderStatus(orderId, status) {
        return this.request(`/orders/${orderId}/status`, {
            method: 'PUT',
            body: JSON.stringify({ status })
        });
    }

    static async deleteOrder(orderId) {
        return this.request(`/orders/${orderId}`, {
            method: 'DELETE'
        });
    }

    // User Profile
    static async getUserProfile(userId) {
        return this.request(`/user/${userId}/profile`);
    }

    static async updateUserProfile(userId, profileData) {
        return this.request(`/user/${userId}/profile`, {
            method: 'PUT',
            body: JSON.stringify(profileData)
        });
    }

    static async addUserAddress(userId, addressData) {
        return this.request(`/user/${userId}/addresses`, {
            method: 'POST',
            body: JSON.stringify(addressData)
        });
    }

    static async deleteUserAddress(userId, addressId) {
        return this.request(`/user/${userId}/addresses/${addressId}`, {
            method: 'DELETE'
        });
    }

    // Admin Functions
    static async createProduct(productData) {
        return this.request('/admin/products', {
            method: 'POST',
            body: JSON.stringify(productData)
        });
    }

    static async updateProduct(productId, productData) {
        return this.request(`/admin/products/${productId}`, {
            method: 'PUT',
            body: JSON.stringify(productData)
        });
    }

    static async deleteProduct(productId) {
        return this.request(`/admin/products/${productId}`, {
            method: 'DELETE'
        });
    }

    static async getAdminStats() {
        return this.request('/admin/stats');
    }

    static async getAllUsers() {
        return this.request('/admin/users');
    }
}

// Enhanced Shop Functions with Backend Integration
class EnhancedShop {
    constructor() {
        this.currentUser = JSON.parse(localStorage.getItem('currentUser')) || null;
        this.api = LockmasterAPI;
    }

    // Override the original shop functions to use backend
    async initializeShop() {
        try {
            // Load products from backend
            const response = await this.api.getProducts({
                category: 'all',
                per_page: 50
            });
            
            this.products = response.products;
            this.loadProducts();
            this.updateCartCount();
            this.setupEventListeners();
            
            console.log('✅ Shop initialized with backend data');
        } catch (error) {
            console.error('❌ Failed to load products from backend:', error);
            // Fallback to sample products
            this.products = [...sampleProducts];
            this.loadProducts();
            this.updateCartCount();
            this.setupEventListeners();
        }
    }

    async addToCart(productId) {
        if (!this.currentUser) {
            this.showNotification("Please login to add items to cart!", "warning");
            this.showLogin();
            return;
        }

        const product = this.products.find(p => p.id === productId);
        if (!product) return;

        const existingItem = this.cart.find(item => item.id === productId);
        if (existingItem) {
            existingItem.quantity += 1;
        } else {
            this.cart.push({
                ...product,
                quantity: 1
            });
        }

        this.updateCartCount();
        this.saveCart();
        this.showNotification("Product added to cart!", "success");
    }

    async placeOrder() {
        const form = document.getElementById("checkoutForm");
        if (!form.checkValidity()) {
            form.reportValidity();
            return;
        }

        try {
            const orderData = {
                user_id: this.currentUser ? this.currentUser.id : null,
                customer_name: document.getElementById("customerName").value,
                customer_phone: document.getElementById("customerPhone").value,
                customer_email: document.getElementById("customerEmail").value,
                customer_address: document.getElementById("customerAddress").value,
                items: this.cart.map(item => ({
                    id: item.id,
                    name: item.name,
                    price: item.price,
                    quantity: item.quantity
                })),
                payment_method: document.getElementById("paymentMethod").value,
                payment_proof: document.getElementById("paymentProof").files[0]?.name || "No file uploaded",
                order_notes: document.getElementById("orderNotes").value
            };

            const response = await this.api.createOrder(orderData);
            
            // Clear cart
            this.cart = [];
            this.updateCartCount();
            this.saveCart();

            // Reset form
            form.reset();

            new bootstrap.Modal(document.getElementById("checkoutModal")).hide();
            this.showNotification("Order placed successfully! Order ID: " + response.order_id, "success");
            
        } catch (error) {
            console.error('Order placement failed:', error);
            this.showNotification("Failed to place order. Please try again.", "error");
        }
    }

    async loadProducts() {
        const grid = document.getElementById("productsGrid");
        let filteredProducts = this.products;

        if (this.currentCategory !== "all") {
            filteredProducts = this.products.filter(p => p.category === this.currentCategory);
        }

        const startIndex = (this.currentPage - 1) * this.productsPerPage;
        const endIndex = startIndex + this.productsPerPage;
        const pageProducts = filteredProducts.slice(startIndex, endIndex);

        if (this.currentPage === 1) {
            grid.innerHTML = "";
        }

        pageProducts.forEach(product => {
            const productCard = this.createProductCard(product);
            grid.appendChild(productCard);
        });

        // Show/hide load more button
        const loadMoreBtn = document.querySelector('button[onclick="loadMoreProducts()"]');
        if (endIndex >= filteredProducts.length) {
            loadMoreBtn.style.display = "none";
        } else {
            loadMoreBtn.style.display = "inline-block";
        }
    }

    async searchProducts() {
        const searchTerm = document.getElementById("productSearch").value.toLowerCase();
        
        try {
            const response = await this.api.getProducts({
                search: searchTerm,
                category: this.currentCategory !== 'all' ? this.currentCategory : undefined
            });
            
            this.products = response.products;
            this.loadProducts();
        } catch (error) {
            console.error('Search failed:', error);
            // Fallback to local search
            const filteredProducts = this.products.filter(
                product =>
                    product.name.toLowerCase().includes(searchTerm) ||
                    product.description.toLowerCase().includes(searchTerm)
            );

            const grid = document.getElementById("productsGrid");
            grid.innerHTML = "";

            filteredProducts.forEach(product => {
                const productCard = this.createProductCard(product);
                grid.appendChild(productCard);
            });
        }
    }

    // Enhanced login with backend
    async login(email, password) {
        try {
            const response = await this.api.login({ email, password });
            
            this.currentUser = {
                id: response.user.id,
                name: response.user.name,
                email: response.user.email,
                phone: response.user.phone
            };
            
            localStorage.setItem("currentUser", JSON.stringify(this.currentUser));
            this.checkAuthStatus();
            this.initializeShop();
            
            new bootstrap.Modal(document.getElementById("loginModal")).hide();
            this.showNotification("Login successful!", "success");
            
        } catch (error) {
            this.showNotification("Invalid email or password!", "error");
        }
    }

    // Enhanced registration with backend
    async register(userData) {
        try {
            const response = await this.api.register(userData);
            
            this.currentUser = {
                id: response.user_id,
                name: userData.name,
                email: userData.email,
                phone: userData.phone
            };
            
            localStorage.setItem("currentUser", JSON.stringify(this.currentUser));
            this.checkAuthStatus();
            this.initializeShop();
            
            new bootstrap.Modal(document.getElementById("registerModal")).hide();
            this.showNotification("Registration successful!", "success");
            
        } catch (error) {
            this.showNotification(error.message || "Registration failed!", "error");
        }
    }
}

// Initialize enhanced shop when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    // Check if we're on the shop page
    if (document.getElementById('productsGrid')) {
        window.enhancedShop = new EnhancedShop();
        window.enhancedShop.initializeShop();
    }
});

// Export for global access
window.LockmasterAPI = LockmasterAPI;
window.EnhancedShop = EnhancedShop;


