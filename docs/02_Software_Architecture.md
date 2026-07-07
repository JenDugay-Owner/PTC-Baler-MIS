# SOFTWARE ARCHITECTURE

# Partnership-Based Organization Management Information System (PBO-MIS)

Version: 1.0

Organization:
TESDA Provincial Training Center – Baler

Prepared by:
Jeniffer L. Dugay

Technical Consultant:
OpenAI ChatGPT

Date:
July 2026

---

# 1. SYSTEM OVERVIEW

PBO-MIS is a desktop-based Management Information System developed using Python and the PySide6 framework.

The application is designed to manage qualification information, trainer assignments, industry partners, MOA/MOU monitoring, reports, and user management for TESDA Provincial Training Center – Baler.

The system follows a modular architecture to simplify maintenance and future enhancements.

---

# 2. TECHNOLOGY STACK

Programming Language
- Python 3.14

GUI Framework
- PySide6

Database
- SQLite

ORM
- SQLAlchemy

Reporting
- ReportLab

Excel Export
- OpenPyXL

IDE
- Visual Studio Code

Version Control
- Git (Future)

---

# 3. APPLICATION ARCHITECTURE

The application uses a layered architecture.

Presentation Layer
- Login Window
- Dashboard
- Main Window
- Reports
- Settings

Business Logic Layer
- Controllers
- Services

Data Access Layer
- SQLAlchemy
- SQLite

Database Layer
- SQLite Database

---

# 4. PROJECT STRUCTURE

PBO-MIS/

app/
- config/
- controllers/
- database/
- models/
- modules/
- services/
- ui/
- utils/

assets/
backup/
docs/
exports/
installer/
logs/
releases/
reports/

main.py

requirements.txt

---

# 5. VERSION 1 MODULES

Dashboard

Qualification Registry

Trainer Assignment

Industry Partners

MOA/MOU Management

Reports

User Management

Settings

---

# 6. USER INTERFACE DESIGN

The application follows a Windows 11 / Microsoft Office inspired interface.

Design Principles

- Clean layout
- Professional appearance
- Left navigation panel
- Header toolbar
- Dashboard cards
- Status bar
- Consistent typography
- Blue accent color

---

# 7. DATABASE ARCHITECTURE

The database uses SQLite with SQLAlchemy ORM.

The database layer is isolated from the user interface.

All database transactions pass through SQLAlchemy sessions.

---

# 8. SECURITY

User authentication

Role-based access

Audit logging

Automatic backups

Password hashing (Future Enhancement)

---

# 9. CODING STANDARDS

PEP 8 compliant

Modular programming

Reusable components

Meaningful variable names

Comprehensive comments

Consistent folder organization

---

# 10. DEVELOPMENT ROADMAP

Sprint 1
Project Foundation

Sprint 2
Application Framework

Sprint 3
Qualification Registry

Sprint 4
Partner Management

Sprint 5
MOA/MOU Management

Sprint 6
Reports

Sprint 7
Testing

Sprint 8
Deployment

---

END OF DOCUMENT