# Hospital Management System

A simple **Hospital Management System** built with **Django** and **MySQL**, allowing management of **Doctors, Patients, Departments, and Appointments**.
This project provides an intuitive interface for hospital staff to register patients, assign doctors, and track appointments efficiently.

---

## 🛠 Features

### Doctor Management

* Add/Edit/Delete doctors
* Assign doctors to departments
* Store phone, email, specialty, and image

### Department Management

* Add/Edit/Delete hospital departments
* Store department name and description

### Patient Management

* Register new patients
* Assign doctors
* Track patient info (Name, Age, Gender, Phone, Address)

### Appointment Booking

* Book appointments for patients with doctors
* View all booked appointments in a table
* Automatically prevents empty submissions

---

## 💻 Technology Stack

* **Backend:** Python 3.x, Django 6.x
* **Database:** MySQL / SQLite
* **Frontend:** HTML, CSS (Responsive), Django Templates
* **Other:** Django ORM, CSRF protection

---

## ⚡ Installation

1. **Clone the repository**

```bash
git clone https://github.com/yourusername/hospital-management.git
cd hospital-management
```

2. **Create virtual environment**

```bash
python -m venv env
# Linux/Mac
source env/bin/activate
# Windows
env\Scripts\activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Apply migrations**

```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Run the development server**

```bash
python manage.py runserver
```

6. **Access the project**

Open your browser and go to `http://127.0.0.1:8000/`

---

## 📁 Project Structure

```
hospital_project/
├── hospital/                 
│   ├── migrations/
│   ├── templates/
│   │   ├── base.html
│   │   ├── doctor_page.html
│   │   ├── patient_page.html
│   │   ├── department_page.html
│   │   └── appointment_page.html
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── hospital_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── manage.py
└── README.md
```




