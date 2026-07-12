# 📒 Vendor_Billing_Management_System
Level 1 Internship Project | Python Programming Domain
A **Python-based Command Line Application** developed as part of my internship at **COGNETIX**.

The **Vendor Billing Management System** helps manage vendor and business contacts efficiently by allowing users to **Add, View, Search, Update, and Delete** contact information. All records are stored permanently in a **JSON file**, making the application lightweight and easy to use.

---

# 🏢 Internship Details

| Details | Information |
|---------|-------------|
| **Company** | COGNETIX |
| **Project Name** | Vendor Billing Management System |
| **Internship** | Python Development Internship |
| **Developer** | Takdir Mahendra Ghonmode |
| **Language** | Python |

---

# 📖 Project Overview

Managing vendor and business contacts manually can become difficult as the number of records grows.

This project provides a **menu-driven contact management system** where users can:

- Store vendor information
- Search records quickly
- Update existing contacts
- Delete unwanted contacts
- Save all data permanently using JSON

The project follows a **modular programming approach**, making the code clean, reusable, and easy to maintain.

---

# ✨ Features

✅ Add New Contact

✅ View All Contacts

✅ Search Contacts by
- Name
- Company
- Category

✅ Update Existing Contact

✅ Delete Contact

✅ Category Selection
- Client
- Vendor
- Partner

✅ Email Validation

✅ Phone Number Validation

✅ JSON File Storage

✅ Persistent Data

✅ Modular Code Structure

---

# 🛠 Technologies Used

- Python 3.x
- JSON
- File Handling
- Functions
- Modular Programming
- Match-Case Statements
- Git & GitHub

---

# 📂 Project Structure

```
Vendor_Billing_Management_System
│
├── src
│   ├── main.py
│   ├── contact.py
│   └── data_handler.py
│
├── contacts.json
├── README.md
└── .gitignore
```

---

# ⚙️ How It Works

The application starts with a menu-driven interface.

```
===== Vendor Billing Management System =====

1. Add Contact
2. View Contacts
3. Search Contact
4. Update Contact
5. Delete Contact
6. Exit
```

Each option performs a different CRUD operation on the contact database.

---

# 💾 Data Storage

All contact information is stored inside

```
contacts.json
```

The application automatically:

- Loads contacts when it starts
- Saves contacts after every Add, Update, or Delete operation
- Handles missing or invalid JSON files gracefully

---

# ✅ Input Validation

The project includes validation for:

### Email Validation

Valid format:

```
name@company.com
```

Invalid emails are rejected.

---

### Phone Number Validation

Phone number must:

- Contain only digits
- Be exactly 10 digits long

Example:

```
9876543210
```

---

### Category Selection

Users can select:

```
1 -> Client

2 -> Vendor

3 -> Partner
```

Invalid choices are handled properly.

---

# 🔍 Search Functionality

Users can search contacts using:

- Name
- Company
- Category

Matching records are displayed immediately.

---

# ✏️ Update Functionality

The application allows users to:

- Search a contact
- Select the desired contact
- Update individual fields
- Keep old values by leaving inputs blank
- Change category if required

---

# 🗑 Delete Functionality

Users can:

- Search contacts
- Select the desired contact
- Confirm before deletion

This prevents accidental data loss.

---

# ▶️ How to Run

### Clone the repository

```bash
git clone https://github.com/TakdirGhonmode/Vendor_Billing_Management_System.git
```

### Move into the project folder

```bash
cd Vendor_Billing_Management_System
```

### Run the application

```bash
python src/main.py
```

---

# 📚 Concepts Used

- Python Functions
- Dictionaries
- Lists
- JSON File Handling
- Exception Handling
- CRUD Operations
- Input Validation
- Modular Programming
- File Operations

# 🎯 Learning Outcomes

Through this internship project, I improved my understanding of:

- Python Programming
- JSON Data Handling
- CRUD Operations
- Modular Project Structure
- Validation Techniques
- File Handling
- Git
- GitHub Version Control

---

# 👨‍💻 Author

**Takdir Mahendra Ghonmode**

Python Developer | Computer Technology Student

GitHub:
https://github.com/TakdirGhonmode

---

# 🙏 Acknowledgement

This project was developed as part of my **Python Development Internship at COGNETIX**.

It helped strengthen my practical knowledge of Python programming, modular development, JSON file handling, and version control using Git and GitHub.

---

⭐ If you found this project useful, consider giving it a **Star** on GitHub!
