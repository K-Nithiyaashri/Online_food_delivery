# 🍔 Food Delivery System

## 📌 Project Description

Food Delivery System is a web-based application developed using Python and Django. It allows customers to explore restaurants, view food menus, add food items to their cart, place orders, and track order status.

## 🛠️ Technologies Used

- Python
- Django
- HTML5
- CSS3
- JavaScript
- MySQL

## ✨ Main Features

### Customer Features
- User Registration and Login
- Customer Profile Management
- Browse Restaurants
- View Food Menus
- Search Restaurants
- Add Food Items to Cart
- Update and Remove Cart Items
- Place Food Orders
- Demo QR Payment with OTP Verification
- View My Orders
- Track Order Status
- Add, Edit and Delete Restaurant Reviews
- Add and Remove Favorite Food Items
- Change Password

### Admin Features
- Admin Dashboard
- Manage Customer Orders
- Update Order Status
- Manage Application Data

## 📂 Project Structure

```text
food_delivery/
│
├── accounts/
├── restaurants/
├── orders/
├── food_delivery/
├── templates/
├── static/
├── media/
├── manage.py
└── README.md
```

## ⚙️ Installation Steps

1. Clone or download the project.
2. Open the project folder in VS Code.
3. Create and activate a virtual environment.

```bash
python -m venv venv
venv\Scripts\activate
```

4. Install dependencies.

```bash
pip install django pymysql pillow
```

5. Configure your MySQL database in `settings.py`.

6. Run migrations.

```bash
python manage.py makemigrations
python manage.py migrate
```

7. Create a superuser.

```bash
python manage.py createsuperuser
```

8. Start the development server.

```bash
python manage.py runserver
```

9. Open your browser:

```text
http://127.0.0.1:8000/
```

## 💳 Payment Information

The project uses a demo QR payment and OTP verification system for demonstration purposes. It does not process real payments or send actual SMS messages.

## 👩‍💻 Developed Using

Python | Django | MySQL | HTML | CSS | JavaScript

## 🎯 Project Objective

To develop a user-friendly online food ordering platform that simplifies restaurant browsing, food ordering, payment demonstration, and order tracking.