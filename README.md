# 🏨 Hotel Management System

A modern, web-based hotel management system built with Flask that helps manage room bookings, guest information, and room availability.

## ✨ Features

- **Dashboard Overview** - Real-time statistics and quick access to key features
- **Room Management** - View all rooms with availability status and pricing
- **Booking System** - Create new bookings with automatic price calculation
- **Booking Management** - View all bookings, check out guests, and manage reservations
- **Responsive Design** - Works seamlessly on desktop and mobile devices

## 🛠️ Technology Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS with Font Awesome icons
- **Templates**: Jinja2 templating engine

## 📋 Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

## 🚀 Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/hotel-management-system.git
   cd hotel-management-system




---

## 📁 Separate README for app.py

```markdown
# 🐍 app.py - Hotel Management System Backend

## 📋 Overview

This is the main Flask application file that powers the Hotel Management System. It handles all the backend logic, routing, and data management.

## 🏗️ Application Structure

### 🔑 Core Components

- **Flask App Configuration**
- **In-Memory Data Storage** (rooms and bookings)
- **Route Handlers**
- **Business Logic**

### 📊 Data Models

#### Room Structure
```python
{
    "id": 1,
    "number": "101", 
    "type": "Single",
    "price": 100,
    "available": True
}
