# 🌿 HealthyIO

[![Live Demo](https://img.shields.io/badge/Live_Demo-Visit_App-10b981?style=for-the-badge&logo=render&logoColor=white)](https://healthyio-30ml.onrender.com)
![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)
![Groq](https://img.shields.io/badge/AI-Groq_Llama_3-f55036?style=for-the-badge)

> **Your Health, Our Shared Future.** <br>
> A modern AI-powered health and wellness SaaS platform aligned with UN Sustainable Development Goal 3 (Good Health and Well-being).

🔗 **Live Application:** [https://healthyio-30ml.onrender.com](https://healthyio-30ml.onrender.com)

---

## 🚀 Overview

HealthyIO is a full-stack health and wellness platform built to help users track daily vitals—including sleep, hydration, workouts, and nutrition—while providing real-time AI coaching via Groq's Llama 3.3 70B model. The app features a responsive glassmorphic interface, custom wellness scoring, automated PDF health reports, and scheduled email reminders.

---

## ✨ Features

* **Vitals & Activity Tracking:** Log and monitor daily sleep cycles, water intake, workouts, and nutrition history.
* **Healy AI Coach:** Context-aware, floating AI chatbot powered by `Llama-3.3-70b-versatile` (via Groq API) for instant, conversational health guidance.
* **Downloadable PDF Reports:** Dynamically generate and export structured PDF progress reports from historical health logs using `xhtml2pdf`.
* **Automated Email Reminders:** Free daily reminder system powered by a token-protected Django webhook (`/trigger-reminders/`) and `cron-job.org`.
* **Glassmorphic UI & UX:**
  * Responsive navigation bar with desktop dropdowns, collapsible mobile menu, and global food search.
  * Smart Dark Mode toggle with automatic color overrides and floating toast notifications.
  * Interactive 4-7-8 breathing rhythm wave animations and parallax health particles.
* **Gamification & Tips:** Built-in health trivia game and daily wellness tips to encourage consistent habits.
* **Authentication:** Secure login and registration with Google OAuth SSO via `django-allauth`.

---

## 🛠️ Tech Stack

* **Backend:** Python, Django, PostgreSQL
* **Frontend:** HTML5, Tailwind CSS, JavaScript, Lucide Icons
* **AI Integration:** Groq API (Llama 3.3 70B)
* **PDF Generation:** `xhtml2pdf`
* **Authentication:** Google OAuth (`django-allauth`)
* **Automation:** `cron-job.org` (Webhook scheduling)
* **Hosting:** Render

---

## 📋 Prerequisites

* Python 3.10+
* PostgreSQL installed and running locally
* Git
* Free [Groq API Key](https://console.groq.com/)
* Google Cloud Console project configured for OAuth 2.0
* Gmail account with 2-Step Verification and a 16-character App Password (for email reminders)

---

## ⚙️ Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/Lakshaya7/healthyio.git
cd healthyio
```

### 2. Set up a Virtual Environment & Install Dependencies
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

Ensure your `requirements.txt` includes:
```text
Django>=4.2,<5.0
psycopg2-binary==2.9.9
django-allauth==0.61.1
groq==0.4.2
python-dotenv==1.0.1
xhtml2pdf==0.2.11
```

Install the packages:
```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Create a `.env` file in the root directory:
```env
DEBUG=True
SECRET_KEY=your_django_secret_key
DATABASE_URL=postgres://user:password@localhost:5432/healthyio_db
GROQ_API_KEY=your_groq_api_key
EMAIL_USER=your_gmail_address
EMAIL_PASS=your_16_letter_app_password
CRON_TOKEN=healthyio-secret-123
```

### 4. Apply Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Run the Development Server
```bash
python manage.py runserver
```
Open `http://localhost:8000` in your browser.

---

## 📂 Project Structure

```text
healthyio_project/
├── core/
│   ├── templates/core/         # base.html, home.html, dashboard.html, pdf_report.html, etc.
│   ├── management/commands/    # send_reminders.py
│   ├── models.py               # Database schemas
│   ├── views.py                # Application logic, PDF export, and cron webhook
│   └── urls.py                 # App routes
├── healthyio_project/
│   ├── settings.py             # Django, DB, Email, and Allauth configuration
│   └── urls.py                 # Root URL routing
├── requirements.txt            # Python dependencies
└── manage.py                   # Django CLI utility
```

---

## 🌐 Deployment & Free Cron Automation

HealthyIO is deployed on **Render** at [https://healthyio-30ml.onrender.com](https://healthyio-30ml.onrender.com).

To run daily email reminders without using paid cron job instances:
1. Add `DATABASE_URL`, `GROQ_API_KEY`, `EMAIL_USER`, `EMAIL_PASS`, and `CRON_TOKEN` in your Render Web Service **Environment** settings.
2. Create a free account at [cron-job.org](https://cron-job.org/).
3. Create a daily cron job (e.g., 9:00 AM) targeting:
   ```text
   https://healthyio-30ml.onrender.com/trigger-reminders/?token=your_cron_token
   ```

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome.
1. Fork the repository.
2. Create a feature branch (`git checkout -b feature/AmazingFeature`).
3. Commit your changes (`git commit -m 'Add AmazingFeature'`).
4. Push to the branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

---

## 📝 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 👨‍💻 Author

**Lakshaya Sharma**
* GitHub: [@Lakshaya7](https://github.com/Lakshaya7)
* Live App: [HealthyIO](https://healthyio-30ml.onrender.com)

---
*Built with ❤️ to support UN SDG Goal 3 (Good Health and Well-being).*
