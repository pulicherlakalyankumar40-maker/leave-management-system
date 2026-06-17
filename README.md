# Leave Management System (Flask + MySQL)

## 📌 Overview

This is a full-stack Leave Management System built using Flask and MySQL. It allows employees to apply for leave and admins to approve or reject leave requests.

---

## 🚀 Features

### 👨‍💼 Employee

* Register and login
* Apply for leave
* View leave status
* Dashboard with leave statistics

### 🧑‍💻 Admin

* View all leave requests
* Approve or reject leaves
* Track employee leave history

---

## 🛠️ Tech Stack

* Python
* Flask
* MySQL
* HTML
* CSS

---

## 📁 Project Structure

```
LeaveManagementSystem/
│
├── app.py
├── templates/
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── apply_leave.html
│   ├── view_leaves.html
│   └── admin_dashboard.html
│
├── static/
│   └── style.css
│
└── database.sql
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```
git clone https://github.com/your-username/LeaveManagementSystem.git
```

### 2. Install dependencies

```
pip install flask mysql-connector-python
```

### 3. Setup database

* Create MySQL database: `leave_management`
* Import tables from `database.sql`

### 4. Run the application

```
python app.py
```

---

## 🔐 Login Credentials (Demo)

### Admin

```
Email: admin@gmail.com
Password: admin123
```

---

## 📊 Key Modules

* Authentication system (Login/Register)
* Role-based access (Admin / Employee)
* Leave request system
* Approval workflow
* Dashboard analytics

---

## 📸 Screenshots

Add screenshots here:

* Login Page
* Dashboard
* Apply Leave Page
* Admin Panel

---

## 🎯 Future Improvements

* Email notifications
* Password encryption (hashing)
* Search and filters
* Responsive mobile UI
* Charts for analytics

---

## 👨‍💻 Author

Kalyan Kumar
B.Tech CSE (Data Science)
