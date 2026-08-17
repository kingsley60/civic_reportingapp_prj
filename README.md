# Civify NG 🇳🇬

**Civify NG** is a civic issue reporting platform built with Django that enables citizens to report community problems such as damaged roads, poor waste management, drainage issues, water problems, electricity faults, and other civic concerns.

The platform provides a structured way for citizens to submit reports, track their progress, interact with reports, and receive updates while giving administrators and authorized officials tools to manage and respond to reported issues.

---

## 📌 Project Overview

Many civic issues go unreported because citizens may not know where or how to report them.

**Civify NG** provides a centralized digital platform where citizens can:

* Report civic issues.
* Add descriptions and photographs.
* Provide location information.
* Categorize reports.
* Set report priority.
* Track the status of submitted reports.
* View their previous reports.
* Upvote reports.
* Comment on reports.
* Receive notifications when report statuses change.

Administrators and authorized staff can manage reports and update their progress.

---

## 🚀 Features

### 👤 Citizen Features

* User registration and authentication
* User login/logout
* Citizen dashboard
* Create civic reports
* Upload images with reports
* Add location information
* Select issue category
* Select report priority
* View submitted reports
* View individual report details
* Track report status
* Upvote reports
* Comment on reports
* Receive notifications
* Pagination for reports
* Empty-state handling for pages with no reports

### 🛠️ Report Management

Reports follow a structured workflow:

```text
Pending
   ↓
Under Review
   ↓
In Progress
   ↓
Resolved
```

Administrators or authorized staff can review reports and update their status.

### 🔔 Notifications

Users can receive notifications when important changes occur, including updates to the status of their reports.

### 🧑‍💼 Administration

Django's administrative interface provides tools for authorized administrators to manage:

* Users
* Reports
* Comments
* Upvotes
* Notifications
* Report categories
* Report priorities
* Report statuses

### 📊 Dashboard

The dashboard provides an overview of civic reports and their current status.

---

## 🏗️ Technology Stack

| Technology       | Purpose                               |
| ---------------- | ------------------------------------- |
| Python           | Backend programming language          |
| Django           | Web framework                         |
| PostgreSQL       | Production database                   |
| SQLite           | Local development database (optional) |
| HTML5            | Page structure                        |
| CSS3             | Styling                               |
| JavaScript       | Client-side interactions              |
| Bootstrap        | Responsive UI                         |
| Django Templates | Frontend rendering                    |
| Gunicorn         | Production WSGI server                |
| Render           | Cloud deployment                      |

---

## 📂 Project Structure

A simplified project structure looks like this:

```text
civic_reportingapp_prj/
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── reports/
│   ├── migrations/
│   ├── templates/
│   │   └── reports/
│   │       ├── home.html
│   │       ├── dashboard.html
│   │       ├── create_report.html
│   │       ├── my_reports.html
│   │       ├── report_detail.html
│   │       └── notifications.html
│   │
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── static/
│
├── templates/
│   └── base.html
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

# ⚙️ Installation

## 1. Clone the Repository

```bash
git clone <your-repository-url>
```

Move into the project directory:

```bash
cd civic_reportingapp_prj
```

---

## 2. Create a Virtual Environment

On Windows PowerShell:

```powershell
python -m venv venv
```

Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

If activation is successful, your terminal should show something similar to:

```text
(venv) PS C:\...\civic_reportingapp_prj>
```

---

## 3. Install Dependencies

Install the project's dependencies:

```bash
pip install -r requirements.txt
```

If `requirements.txt` does not exist yet, create it with:

```bash
pip freeze > requirements.txt
```

---

# 🔐 Environment Variables

Sensitive configuration should **not** be committed to GitHub.

Create a `.env` file for local development.

Example:

```env
SECRET_KEY=your-django-secret-key
DEBUG=True

DATABASE_URL=your-database-url
```

For production, these values should be configured through your hosting provider's environment variables.

### Important

Do **not** commit `.env` to GitHub.

Add it to `.gitignore`:

```text
.env
venv/
__pycache__/
*.pyc
db.sqlite3
```

---

# 🗄️ Database

Civify NG uses **PostgreSQL** for production.

The Django database configuration can use `DATABASE_URL`:

```python
import dj_database_url

DATABASES = {
    "default": dj_database_url.config(
        default=os.getenv("DATABASE_URL")
    )
}
```

Make sure `dj-database-url` is included in `requirements.txt`.

---

# 🔄 Run Database Migrations

After installing dependencies, run:

```bash
python manage.py makemigrations
```

Then:

```bash
python manage.py migrate
```

---

# 👨‍💼 Create an Administrator

Create a Django superuser:

```bash
python manage.py createsuperuser
```

Follow the prompts to enter:

* Username
* Email address
* Password

The Django administration interface will normally be available at:

```text
/admin/
```

For example, when running locally:

```text
http://127.0.0.1:8000/admin/
```

---

# ▶️ Run the Development Server

Start Django:

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

---

# 🧪 Running Checks

Before deployment, run Django's system checks:

```bash
python manage.py check
```

You should see:

```text
System check identified no issues (0 silenced).
```

---

# 🏭 Production Deployment

Civify NG can be deployed using **Render**.

The production architecture is:

```text
User
  │
  ▼
Civify NG
  │
  ▼
Django / Gunicorn
  │
  ▼
PostgreSQL
```

---

## Render Deployment

### 1. Create a PostgreSQL Database

Create a PostgreSQL database in Render.

Copy the database connection URL provided by Render.

---

### 2. Create a Web Service

Connect the Civify NG GitHub repository to Render and create a Web Service.

Configure the build command:

```bash
pip install -r requirements.txt
```

Configure the start command:

```bash
gunicorn config.wsgi:application
```

---

## 3. Configure Environment Variables

Add the following environment variables to the Render service:

```text
SECRET_KEY
DEBUG
DATABASE_URL
```

For production:

```text
DEBUG=False
```

`DATABASE_URL` should contain the PostgreSQL connection string provided by Render.

---

## 4. Run Production Migrations

After deployment, run:

```bash
python manage.py migrate
```

If using Render Shell, the command can be executed directly inside the deployed service.

---

## 5. Create the Production Admin Account

The local development database and production PostgreSQL database are separate databases.

Therefore, a local Django superuser does **not automatically appear** in the production database.

Create the production administrator from the Render Shell:

```bash
python manage.py createsuperuser
```

Then log into:

```text
https://your-civify-domain.onrender.com/admin/
```

---

# 🔒 Security

Before deploying Civify NG to production:

* Set `DEBUG=False`.
* Use a strong Django `SECRET_KEY`.
* Never commit `.env`.
* Never expose database credentials.
* Configure allowed hosts correctly.
* Use HTTPS in production.
* Keep dependencies updated.
* Restrict administrative access appropriately.
* Use Django's built-in authentication and authorization mechanisms.

---

# 🗺️ Report Data

A civic report can contain information such as:

* Title
* Description
* Category
* Image
* Latitude
* Longitude
* Location name
* Priority
* Status
* Reporter
* Date created

Example categories include:

```text
Road
Waste
Water
Electricity
Drainage
Security
Other
```

The available categories can be extended as the project evolves.

---

# 📋 Report Priority

Reports can be assigned different priority levels:

```text
Low
Medium
High
Critical
```

This helps administrators identify issues that may require urgent attention.

---

# 🔄 Report Status

The report status system provides citizens with visibility into the progress of their submissions.

| Status       | Meaning                                        |
| ------------ | ---------------------------------------------- |
| Pending      | Report has been submitted but not yet reviewed |
| Under Review | Report is being assessed                       |
| In Progress  | Action is being taken                          |
| Resolved     | Issue has been addressed                       |

---

# 👥 User Roles

### Citizen

Citizens can:

* Create reports
* View their reports
* Track report progress
* Comment
* Upvote
* Receive notifications

### Administrator / Staff

Authorized staff can:

* Review reports
* Update report status
* Manage reports
* Manage users
* Moderate comments
* Manage other application data

---

# 🧩 Core Django Components

The main Django application is the `reports` app.

Important components include:

### Models

The application contains models for functionality such as:

* Reports
* Comments
* Upvotes
* Notifications

### Forms

Django ModelForms are used for handling report submission and validation.

### Views

Core views include functionality for:

* Home page
* Dashboard
* Create report
* My reports
* Report details
* All reports
* Upvoting
* Notifications

### Templates

Django templates provide the user interface for citizens and administrators.

---

# 🧪 Testing

Run Django's test suite with:

```bash
python manage.py test
```

You should also manually test:

1. User registration
2. User login
3. Report creation
4. Image upload
5. Location submission
6. Report status updates
7. My Reports
8. Report pagination
9. Comments
10. Upvotes
11. Notifications
12. Admin functionality
13. PostgreSQL connectivity
14. Production deployment

---

# 🛠️ Development Workflow

A typical development workflow is:

```text
1. Create/modify feature
        ↓
2. Update models/forms/views/templates
        ↓
3. Run makemigrations
        ↓
4. Run migrate
        ↓
5. Run python manage.py check
        ↓
6. Test locally
        ↓
7. Commit changes
        ↓
8. Push to GitHub
        ↓
9. Render deploys the application
        ↓
10. Test production
```

---

# 🌍 Project Goals

Civify NG aims to improve communication between citizens and responsible authorities by providing a transparent and accessible platform for reporting civic problems.

The long-term vision is to make civic reporting:

* Faster
* More transparent
* Easier to track
* More accessible
* Data-driven
* Community-focused

---

# 🔮 Future Improvements

Potential future features include:

* Real-time notifications
* Email notifications
* SMS notifications
* Official government department accounts
* Geographic/map-based reporting
* Advanced report search
* Advanced filtering
* Report analytics
* Geographic issue heatmaps
* Authority response tracking
* Public report statistics
* API integration
* Mobile application
* Image moderation
* Report verification
* Anonymous reporting options
* Civic issue escalation
* Department-based report assignment

---

# 🤝 Contributing

Contributions are welcome.

To contribute:

```bash
git clone <your-repository-url>
cd civic_reportingapp_prj
```

Create a new branch:

```bash
git checkout -b feature/your-feature
```

Make your changes, test them, and commit:

```bash
git add .
git commit -m "Add your feature"
```

Push the branch:

```bash
git push origin feature/your-feature
```

Then open a pull request.

---

# 📄 License

This project is currently a development/portfolio project.

Add an appropriate open-source license here if you decide to make the project open source.

---

# 👨‍💻 Author

**Onyebuchi Okezie**

Civify NG — Civic Issue Reporting Platform

Built with:

**Python · Django · PostgreSQL · HTML · CSS · JavaScript · Bootstrap**

---

## ⭐ Project Status

Civify NG is currently under active development.

Core functionality includes:

* ✅ User authentication
* ✅ Civic issue reporting
* ✅ Report categories
* ✅ Report priorities
* ✅ Report status workflow
* ✅ Admin/staff report management
* ✅ Dashboard
* ✅ My Reports
* ✅ Pagination
* ✅ Comments
* ✅ Upvotes
* ✅ Notifications
* ✅ PostgreSQL support
* ✅ Render deployment

Further improvements are planned for search, filtering, security hardening, analytics, and enhanced civic-authority workflows.
